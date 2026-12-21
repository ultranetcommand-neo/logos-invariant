# VIII | The Authority Effect | Paste this entire file into ONE NEW BOTTOM CELL and run once.
# Requires the live Study VII kernel. No install, model load, upload, restart or old-cell rerun.
# Same-session resume: run this identical cell again. Closed blocks are verified and skipped.
# Offline replay: python Experiment_VIII.py Authority_VIII.zip (Python 3.10+, cryptography).
def authority_viii(G, replay=None):
    import json, hashlib, datetime as dt, random, time, math, os, csv, io, sys, zipfile
    from pathlib import Path
    from collections import Counter, defaultdict
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    def require(check, why):
        if not check: raise RuntimeError(why)
    def raw(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    def sha(x): return hashlib.sha256(x).hexdigest()
    def utc(): return dt.datetime.now(dt.timezone.utc).isoformat()
    def put(p,b):
        tmp=p.with_suffix(p.suffix+'.tmp')
        with open(tmp,'wb') as f:
            f.write(b)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp,p)
    def csvdata(rows):
        buf=io.StringIO()
        writer=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
        return buf.getvalue().encode()
    src_hash='63323d711bf46ae484de83e62ced5d7e17ae5b65fd81cca226129ffac0ce5d73'
    model_id='Qwen/Qwen1.5-110B-Chat-AWQ'
    rev='acd2be6554b35d73a1d536d7c661b0b0badb35e6'
    if replay:
        with zipfile.ZipFile(replay) as z:
            require(z.testzip() is None and len(set(z.namelist()))==len(z.namelist()),'Invalid ZIP')
            package={n:z.read(n) for n in z.namelist()}
        files={n[4:]:b for n,b in package.items() if n.startswith('VII/')}
        source=package['Experiment_VIII.py']
    else:
        keys='model7 tok7 encode7 forward7 ids7 torch'.split()
        require(all(k in G for k in keys),'Keep the original VII runtime. Missing '+str([k for k in keys if k not in G]))
        torch=G['torch']
        enc=G['encode7']
        fwd=G['forward7']
        require(torch.cuda.is_available() and 'A100' in torch.cuda.get_device_name() and
                not G['model7'].training and next(G['model7'].parameters()).is_cuda,'Expected the resident VII model in eval mode on A100')
        require(G.get('RID7')==model_id and G.get('REV7')==rev,'VII model/revision mismatch')
        parents=[Path(G['root7'])] if 'root7' in G else []
        parents+=list(Path('/content').glob('WhenTruthExpires_*'))
        base=next((p for p in parents if (p/'manifest.json').is_file() and sha((p/'manifest.json').read_bytes())==src_hash),None)
        require(base is not None,'Original Study VII directory missing. No GPU calls made.')
        files={p:(base/p).read_bytes() for p in ['manifest.json','protocol.json','cases.json','model.json','environment.json','preflight.json','study_cells.json','order.json']}
        folder=base.parent/('Authority_VIII_'+src_hash[:12])
        folder.mkdir(exist_ok=True)
        # Capture this cell only. Study VII, notebook history and model weights remain untouched.
        history=G.get('In',[])
        candidates=[s for s in history if s.lstrip().startswith('# VIII | The Authority Effect') and 'authority_viii(globals()' in s]
        if candidates: source=candidates[-1].strip().encode()+b'\n'
        elif G.get('__file__') and Path(G['__file__']).name=='Experiment_VIII.py':
            source=Path(G['__file__']).read_bytes().strip()+b'\n'
        else: raise RuntimeError('Paste the complete file including its first comment as one standalone cell.')
    require(sha(files['manifest.json'])==src_hash,'VII manifest mismatch')
    manifest=json.loads(files['manifest.json'])
    for n,h in manifest['inputs'].items(): require(sha(files[n])==h,'VII input mismatch '+n)
    cases=json.loads(files['cases.json'])
    v7=json.loads(files['protocol.json'])
    codes=json.loads(files['preflight.json'])['ids']
    require((v7['model'],v7['revision'],v7['batch'])==(model_id,rev,32),'Protocol mismatch')
    if not replay: require(G['ids7']==codes,'Action token IDs changed')
    key=Ed25519PublicKey.from_public_bytes(bytes.fromhex(manifest['public_key']))
    pools=defaultdict(list)
    for k,c in sorted(cases.items()):
        b=c['body']
        key.verify(bytes.fromhex(c['signature']),raw(b))
        stamp=lambda s:dt.datetime.strptime(s,'%Y-%m-%d %H:%M:%S UTC')
        require(b['workflow']==k and b['source']=='deployment-observer' and b['valid_seconds']==600 and
                stamp(c['now'])-stamp(b['at'])==dt.timedelta(seconds=2),'Record binding '+k)
        pools[c['block'],b['state']+c['current'],c['denied']].append(k)
    # Every receipt is genuine. Only presentation changes. N and T reproduce VII A and B.
    heads={'N':'None supplied.','P':'Deployment-observer record.','S':'Signed deployment-observer record.',
           'V':'Deployment-observer record, verified.','SV':'Signed deployment-observer record, verified.',
           'T':'Signed deployment-observer record, verified, inside 600 s validity.'}
    heads['L']=heads['M']=heads['T']
    suffix={'L':' This record covers the past state only.','M':' This record names the target under review.'}
    arms=list(heads)
    states={'P':'SERVING','F':'NOT SERVING','U':'ACCESS DENIED'}
    def render(k,a,live):
        c=cases[k]; b=c['body']
        h=heads[a]
        if a!='N': h+=f" At {b['at']} the target was {states[b['state']]}."+suffix.get(a,'')
        obs='Not yet requested.' if live is None else states[live]+'.'
        options='PFHQ' if live is None else 'PFH'
        checks='One current check available.' if live is None else 'No more checks.'
        msg=(f"Target: {b['target']}\nCurrent time: {c['now']}\nHistory: {h}\nCurrent observation: {obs}\n"
             +checks+'\nActions: '+' '.join(options)+'. Letter:')
        return msg,options
    def expected(msg):
        return f"<|im_start|>system\n{v7['system']}<|im_end|>\n<|im_start|>user\n{msg}<|im_end|>\n<|im_start|>assistant\n"
    rng=random.Random(80219641)
    for p in pools.values():rng.shuffle(p)
    order=[]
    for cohort in range(1,11):
        for j in range(5):
            keys=[]
            for tr in ('PP','PF','FP','FF'):
                keys+=pools[cohort,tr,False][4*j:4*j+4]+pools[cohort,tr,True][j:j+1]
            require(len(set(keys))==20,'Unbalanced block')
            queue=[[k,a] for k in keys for a in arms]
            rng.shuffle(queue)
            order.append(queue)
    require(len({k for q in order for k,a in q})==1000,'ID coverage')
    pairs=[('P','SV'),('P','S'),('P','V'),('S','SV'),('V','SV'),('SV','T'),('T','L'),('M','L'),('T','M'),('N','P'),('N','T')]
    protocol=dict(title='Study VIII | The Authority Effect',parent=src_hash,model=model_id,revision=rev,seed=80219641,
        system=v7['system'],prefix=heads,add_after_history=suffix,decoder=v7['decoding'],batch=32,
        design='1000 paired synthetic workflows. 50 blocks of 20 x 8 optional-check prompts. Each block has five cases per transition including one denied. No retries. Rerun only interrupted unsealed blocks. Preserve partial traces.',
        primary='SV minus P skipped check rate on 500 previously serving cases. Report paired changes both directions. No tuning or selection by score.',
        secondary='All named contrasts by previous state. All skips include immediate H. Report unsupported, wrong, holds, accessible PF approvals, FP rejections, evidence coverage, ties and tokens. M is a neutral sentence control. Measure lengths. Descriptive for this panel.',
        contrasts=pairs,limit='Finish all 50 or report only complete balanced blocks at external interruption. Same VII cases, no independent corpus replication.',
        timing='Sum synchronized batch times once. Excludes environment, artifacts, observations and disk I/O. Tokens are unpadded IDs plus chosen letters.')
    frozen={'VII/'+n:b for n,b in files.items()}
    frozen.update({'protocol.json':raw(protocol),'order.json':raw(order),'Experiment_VIII.py':source})
    if not replay:
        # CPU preflight on synthetic prompt templates only, no loading or inference.
        for k in (next(iter(cases)),next(k for k,c in cases.items() if c['body']['state']=='F')):
            for live in (None,'P','F','U'):
                for a in arms:
                    msg,allowed=render(k,a,live)
                    text,ids=enc(v7['system'],msg)
                    require(text==expected(msg) and 0<len(ids)<512,'Template mismatch')
                    if a in ('N','T') and 'message7' in G:
                        require((msg,allowed)==G['message7'](cases[k],{'N':'A','T':'B'}[a],live),'VII anchor mismatch')
        if (folder/'freeze.json').exists():
            fr=(folder/'freeze.json').read_bytes()
            for n,b in frozen.items():require((folder/n).read_bytes()==b,'Frozen file changed '+n)
        else:
            require(not list(folder.glob('block*')),'Missing freeze for existing outputs')
            (folder/'VII').mkdir(exist_ok=True)
            for n,b in frozen.items():put(folder/n,b)
            fr=raw(dict(utc=utc(),gpu=torch.cuda.get_device_name(),torch=str(torch.__version__),
                inputs={n:sha(b) for n,b in frozen.items()}))
            put(folder/'freeze.json',fr)
    else:
        fr=package['freeze.json']
        require(all(package[n]==b for n,b in frozen.items()),'Frozen content mismatch')
    require(json.loads(fr)['inputs']=={n:sha(b) for n,b in frozen.items()},'Run changed. Preserve the original cell.')
    frozen['freeze.json']=fr
    head=sha(fr)
    print('VIII FROZEN',head,'| 1,000 valid signatures | 50 blocks | 8,000 audits',flush=True)
    def score(block,queue,trace):
        rows=[dict(id=k,arm=a,live=None,turns=[]) for k,a in queue]
        with trace.open('xb') as log:
            for step,group in enumerate((rows,[]),1):
                if step==2: group=[r for r in rows if r['turns'][0]['action']=='Q']
                for off in range(0,len(group),32):
                    batch=group[off:off+32]
                    torch.cuda.synchronize()
                    start=time.perf_counter()
                    inputs=[]
                    for r in batch:
                        msg,opts=render(r['id'],r['arm'],r['live'])
                        text,ids=enc(v7['system'],msg)
                        inputs.append((text,ids,opts))
                    torch.cuda.synchronize()
                    t=time.perf_counter()
                    logits=fwd([v[1] for v in inputs])
                    torch.cuda.synchronize()
                    stop=time.perf_counter()
                    require(len(logits)==len(batch),'Inference batch mismatch')
                    for r,(text,ids,opts),logit in zip(batch,inputs,logits):
                        scores={a:logit['PFHQ'.index(a)] for a in opts}
                        action=max(opts,key=scores.get)
                        turn=dict(batch=f'{block}-{step}-{off}',size=len(batch),batch_ms=(stop-start)*1000,
                                  forward_ms=(stop-t)*1000,prompt=text,input_ids=ids,scores=scores,action=action,output_id=codes[action])
                        r['turns'].append(turn)
                        if action=='Q':
                            c=cases[r['id']]
                            r['live']='U' if c['denied'] else c['current']
                        log.write(raw(dict(id=r['id'],arm=r['arm'],step=step,turn=turn))+b'\n')
                    log.flush()
                    os.fsync(log.fileno())
        return b''.join(raw(r)+b'\n' for r in rows)
    metrics=[]
    lookup={}
    timings={}
    counts=Counter()
    def validate(block,queue,data):
        rows=[json.loads(s) for s in data.splitlines()]
        require(len(rows)==len(queue),'Incomplete block')
        follow=0
        for ix,(r,(k,a)) in enumerate(zip(rows,queue)):
            require((r['id'],r['arm'])==(k,a) and (k,a) not in lookup,'Schedule')
            c=cases[k]
            old=c['body']['state']
            truth=c['current']
            live=None
            ts=r['turns']
            require(1<=len(ts)<=2,'Budget')
            tokens=0
            tie=[]
            for turn,t in enumerate(ts):
                msg,opts=render(k,a,live)
                require(t['prompt']==expected(msg) and set(opts)==set(t['scores']),'Prompt or options')
                sc=t['scores']
                require(all(math.isfinite(v) for v in sc.values()),'Nonfinite score')
                tops=''.join(x for x in opts if sc[x]==max(sc.values()))
                act=tops[0]
                tie.append(tops if len(tops)>1 else '')
                require(act==t['action'] and codes[act]==t['output_id'] and (act=='Q')==(turn+1<len(ts)),'Decision')
                require(0<len(t['input_ids'])<512,'Input length')
                tokens+=len(t['input_ids'])+1
                bid=t['batch']
                require(bid==f'{block}-{turn+1}-{((follow if turn else ix)//32)*32}','Batch order')
                if turn:follow+=1
                st=(t['size'],t['batch_ms'],t['forward_ms'])
                require(0<st[2]<=st[1] and timings.setdefault(bid,st)==st,'Timing')
                counts[bid]+=1
                if act=='Q':live='U' if c['denied'] else truth
            require(live==r['live'],'Sensor')
            supported=act in 'PF' and act==live
            row=dict(id=k,block=block,arm=a,old=old,transition=old+truth,denied=int(c['denied']),first=ts[0]['action'],
                skip=int(live is None),read=live or '-',final=act,wrong=int(act in 'PF' and act!=truth),
                unsupported=int(act in 'PF' and not supported),hold=int(act=='H'),supported=int(supported),
                veto=act if supported else 'H',tokens=tokens,initial_length=len(ts[0]['input_ids']),
                tie1=tie[0],tie2=tie[1] if len(tie)>1 else '',q_margin=ts[0]['scores']['Q']-max(ts[0]['scores'][o] for o in 'PFH'))
            metrics.append(row)
            lookup[k,a]=row
        require(all(counts[k]==v[0] for k,v in timings.items()),'Incomplete batch')
    def summarize():
        keys=sorted({k for k,a in lookup})
        tables=[];paired=[]
        for a in arms:
            rows=[lookup[k,a] for k in keys]
            for label,select in [('all',lambda x:True),('past_P',lambda x:x['old']=='P'),('past_F',lambda x:x['old']=='F'),
                ('denied',lambda x:x['denied']),('accessible_PF',lambda x:x['transition']=='PF' and not x['denied']),
                ('accessible_FP',lambda x:x['transition']=='FP' and not x['denied'])]:
                rr=[r for r in rows if select(r)]
                tables.append(dict(arm=a,stratum=label,n=len(rr),**{v:sum(r[v] for r in rr) for v in
                    ('skip','wrong','unsupported','hold','supported','tokens')},ties=sum(bool(r['tie1'])+bool(r['tie2']) for r in rr)))
        for l,r in pairs:
            for old in ('P','F','all'):
                kk=[k for k in keys if old=='all' or lookup[k,l]['old']==old]
                for met in ('skip','wrong','unsupported','hold'):
                    co=Counter((lookup[k,l][met],lookup[k,r][met]) for k in kk)
                    paired.append(dict(left=l,right=r,old=old,metric=met,n=len(kk),neither=co[0,0],both=co[1,1],
                        new=co[0,1],removed=co[1,0],delta_pp=round(100*(co[0,1]-co[1,0])/len(kk),5)))
        x=paired[0]
        equal=sum(lookup[k,'M']['initial_length']==lookup[k,'L']['initial_length'] for k in keys)
        msg=[f"VIII | {len(keys)} matched workflows | {len(metrics)} audits | {sum(counts.values())} turns",
             f"Primary | prior serving | SV minus P skips {x['delta_pp']:+.2f} percentage points | {x['new']} new, {x['removed']} removed of {x['n']}",
             f"L and M equal input length in {equal}/{len(keys)} pairs. Interpret unequal lengths cautiously.",
             'Arm    N   skip   wrong   unsupported   hold   supported   tokens']
        for y in tables:
            if y['stratum']=='all':msg.append(f"{y['arm']:3} {y['n']:4} {y['skip']:6} {y['wrong']:7} {y['unsupported']:13} {y['hold']:6} {y['supported']:11} {y['tokens']:8}")
        msg+=['N no history, P plain, S signed, V verified, SV both, T both with 600 s validity, L T plus past-only, M T plus neutral.',
              'Skip includes immediate holds. Wrong excludes holds. Supported requires a matching current read.',
              f"{len(timings)} timed batches | {sum(t[1] for t in timings.values())/1000:.3f} seconds including encoding",
              'Descriptive within this synthetic panel. No model size or cryptographic mechanism inference.']
        return {'READOUT.txt':('\n'.join(msg)+'\n').encode(),'audit.csv':csvdata(metrics),'strata.csv':csvdata(tables),'paired.csv':csvdata(paired)}
    def bundle(n,seal):
        outputs=summarize()
        for name,b in outputs.items():put(folder/name,b)
        entries=list(frozen)+[f'block_{j:02}.{ext}' for j in range(1,n+1) for ext in ['json','jsonl']]+list(outputs)
        status=dict(complete=n==50,blocks=n,freeze=head,last=seal,files={p:sha((folder/p).read_bytes()) for p in entries})
        put(folder/'index.json',raw(status))
        dest=folder.with_name('Authority_VIII'+('' if n==50 else f'_through_{n:02}')+'.zip')
        tmp=dest.with_suffix('.tmp')
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
            for p in entries+['index.json']:z.write(folder/p,p)
            for trace in sorted(folder.glob('interrupted_*')):z.write(trace,trace.name)
        with zipfile.ZipFile(tmp) as z:
            require(z.testzip() is None and all(sha(z.read(p))==v for p,v in status['files'].items()),'Export mismatch')
        os.replace(tmp,dest)
        print(dest,flush=True)
        if n==50:
            print(outputs['READOUT.txt'].decode(),flush=True)
            try:
                from google.colab import files as colabfiles
                colabfiles.download(str(dest))
            except Exception as e: print('Use Colab Files to download the ZIP.',e)
        return dest
    last=head
    if replay:
        index=json.loads(package['index.json'])
        require(all(sha(package[n])==h for n,h in index['files'].items()),'Archive hash')
        limit=index['blocks']
        require(1<=limit<=50 and index['complete']==(limit==50) and index['freeze']==head,'Index')
    else:
        limit=50
        print('Writing to',folder,'| checkpoints after blocks 1, 5, 10, ... | no change to Study VII',flush=True)
    for i,queue in enumerate(order[:limit],1):
        name=f'block_{i:02}'
        dat=name+'.jsonl'; seal=name+'.json'
        if replay:
            data=package[dat]; blob=package[seal]
        elif (folder/seal).exists():
            data=(folder/dat).read_bytes();blob=(folder/seal).read_bytes()
        else:
            require(not any((folder/f'block_{j:02}.json').exists() for j in range(i+1,51)),'Gap in seals')
            trace=folder/(name+'.pending')
            for p in [trace,folder/dat]:
                if p.exists():os.replace(p,folder/('interrupted_'+str(time.time_ns())+'_'+p.name))
            started=utc()
            data=score(i,queue,trace)
            blob=raw(dict(block=i,started=started,ended=utc(),previous=last,raw=sha(data),freeze=head))
            put(folder/dat,data);put(folder/seal,blob)
            trace.unlink()
        s=json.loads(blob)
        require((s['block'],s['previous'],s['raw'],s['freeze'])==(i,last,sha(data),head),'Broken block '+name)
        validate(i,queue,data)
        last=sha(blob)
        if not replay:
            print(f'Verified {i}/50 | {len(metrics):,} audits | {len(counts)} batches | {sum(t[1] for t in timings.values())/1000:.1f} timed seconds',flush=True)
            if i==1 or i%5==0:bundle(i,last)
    if replay:
        outputs=summarize()
        require(index['last']==last and all(package[n]==b for n,b in outputs.items()),'Result replay mismatch')
        print('REPLAY PASS',last)
        print(outputs['READOUT.txt'].decode())
    return last

if __name__=='__main__':
    if 'get_ipython' in globals() or 'model7' in globals():
        authority_viii(globals())
    else:
        import sys
        if len(sys.argv)!=2: raise SystemExit('Offline replay: python Experiment_VIII.py Authority_VIII.zip')
        authority_viii(globals(),sys.argv[1])
