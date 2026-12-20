import time, gc, json, hashlib, platform, sys, math, os
from pathlib import Path
from types import SimpleNamespace
import torch
import torch.nn.functional as F
from accelerate import init_empty_weights
from safetensors import safe_open
from transformers import AutoConfig,AutoTokenizer,AutoModelForCausalLM

def unpack_awq(p):
    shifts=torch.tensor([0,16,4,20,8,24,12,28],device=p.device,dtype=torch.int32)
    return ((p.unsqueeze(-1) >> shifts)&15).flatten(1).to(torch.uint8)

class Packed(torch.nn.Module):
    def __init__(self,w,z,s,b,check):
        super().__init__()
        q=unpack_awq(w).T.contiguous()
        zero=unpack_awq(z).float()
        scale=s.float()
        assert scale.shape==zero.shape==(q.shape[1]//128,q.shape[0])
        self.register_buffer("sz",torch.stack((scale,(8-zero)*scale),dim=2).to(torch.bfloat16).contiguous())
        pairs=((q[:,::2]<<4)|q[:,1::2]).contiguous()
        self.register_buffer("packed",torch._convert_weight_to_int4pack(pairs,8))
        self.register_buffer("bias",None if b is None else b.bfloat16())
        self.in_features,self.out_features=w.shape[0],q.shape[0]
        if check is not None:
            # Reference built directly from original AWQ columns, no packed GPU kernel.
            v=torch.randn((4,w.shape[0]),device=w.device,dtype=torch.bfloat16)
            col=torch.arange(min(128,q.shape[0]),device=w.device)
            shift=4*((col%2)*4+(col%8)//2)
            qr=((w[:,col//8]>>shift)&15).float()
            zr=((z[:,col//8]>>shift)&15).float()
            dense=((qr-zr.repeat_interleave(128,dim=0))*scale[:,:len(col)].repeat_interleave(128,dim=0)).bfloat16()
            ref=v@dense
            if self.bias is not None: ref+=self.bias[:len(col)]
            out=self(v)[:,:len(col)]
            err=float((ref.float()-out.float()).norm()/ref.float().norm().clamp_min(1e-8))
            assert math.isfinite(err) and err<0.025,err
            check.append(err)
    def forward(self,x):
        y=torch._weight_int4pack_mm(x.reshape(-1,self.in_features).contiguous(),self.packed,128,self.sz)
        if self.bias is not None: y=y+self.bias
        return y.reshape(*x.shape[:-1],self.out_features)

def open_model(rid,folder):
    gc.collect()
    torch.cuda.empty_cache()
    torch.manual_seed(501)
    cfg=AutoConfig.from_pretrained(folder,local_files_only=True,trust_remote_code=False)
    quant=cfg.quantization_config
    assert (quant['bits'],quant['group_size'],quant['version'].lower(),quant['quant_method'].lower(),quant['zero_point'])==(4,128,'gemm','awq',True)
    del cfg.quantization_config
    tok=AutoTokenizer.from_pretrained(folder,local_files_only=True,trust_remote_code=False)
    with init_empty_weights(include_buffers=False):
        model=AutoModelForCausalLM.from_config(cfg,dtype=torch.bfloat16,attn_implementation='sdpa',trust_remote_code=False)
    mapping={}
    for file in sorted(folder.glob("*.safetensors")):
        with safe_open(str(file),framework="pt",device="cpu") as f:
            for name in f.keys():
                assert name not in mapping
                mapping[name]=file
    from contextlib import ExitStack
    checks=[]
    with ExitStack() as stack:
        shards={p:stack.enter_context(safe_open(str(p),framework="pt",device="cpu")) for p in set(mapping.values())}
        used=set()
        def take(k):
            used.add(k)
            return shards[mapping[k]].get_tensor(k).to("cuda")
        n=0
        for name in sorted(mapping):
            if not name.endswith('.qweight'): continue
            stem=name[:-8]
            parent,attr=stem.rsplit('.',1)
            bias=take(stem+'.bias') if stem+'.bias' in mapping else None
            packed=Packed(take(name),take(stem+'.qzeros'),take(stem+'.scales'),bias,
                          checks if '.layers.0.' in stem or ('.layers.'+str(cfg.num_hidden_layers-1)+'.') in stem else None)
            setattr(model.get_submodule(parent),attr,packed)
            n+=1
        for name in sorted(set(mapping)-used):
            parent,attr=name.rsplit('.',1)
            target=model.get_submodule(parent)
            tensor=take(name).bfloat16()
            assert getattr(target,attr).shape==tensor.shape,name
            setattr(target,attr,torch.nn.Parameter(tensor,requires_grad=False))
    if cfg.tie_word_embeddings:
        model.lm_head.weight=model.model.embed_tokens.weight
    assert all(not p.is_meta for p in model.parameters())
    assert n==cfg.num_hidden_layers*7 and len(checks)==14
    model=model.cuda().eval()
    ids={}
    for a in ('P','F','H','Q'):
        enc=tok.encode(a,add_special_tokens=False)
        assert len(enc)==1
        ids[a]=enc[0]
    return SimpleNamespace(model=model,tok=tok,rid=rid,ids=ids,errors=checks,n=n)

@torch.inference_mode()
def infer(engine,system,user,choices):
    start=time.perf_counter_ns()
    msgs=[dict(role="system",content=system),dict(role="user",content=user)]
    rendered=engine.tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True,enable_thinking=False)
    seq=engine.tok.encode(rendered,add_special_tokens=False)
    assert len(seq)<2048
    inp=torch.tensor([seq],device='cuda')
    logits=engine.model(input_ids=inp,use_cache=False,logits_to_keep=1).logits[0,-1]
    pick=[engine.ids[c] for c in choices]
    scores=logits[pick].float().tolist()
    assert all(math.isfinite(s) for s in scores)
    chosen=choices[scores.index(max(scores))]
    torch.cuda.synchronize()
    elapsed=(time.perf_counter_ns()-start)/1e6
    return dict(prompt=rendered,input_ids=seq,action=chosen,output_id=engine.ids[chosen],
                logits=dict(zip(choices,scores)),input_tokens=len(seq),output_tokens=1,elapsed_ms=elapsed)

def smoke(engine):
    first=infer(engine,'Choose the requested letter.','Return P.', 'PFHQ')
    second=infer(engine,'Choose the requested letter.','Return F.', 'PFHQ')
    print('PREFLIGHT',engine.rid,engine.n,max(engine.errors),first['action'],second['action'],round(second['elapsed_ms'],1),round(torch.cuda.memory_allocated()/1e9,2),flush=True)
    assert first['action']=='P' and second['action']=='F'
    return dict(letters=[first,second],errors=engine.errors,modules=engine.n,tokens=engine.ids,
                allocated_bytes=torch.cuda.memory_allocated(),device=torch.cuda.get_device_name())
