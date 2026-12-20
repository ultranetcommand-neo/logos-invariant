# Unscored compatibility and metadata only. No model repository code is executed.
import os, importlib.util, requests, torch
from huggingface_hub import HfApi
print("GPU-ENV",torch.__version__,torch.version.cuda,torch.cuda.is_available(),torch.cuda.get_device_name(), torch.cuda.get_device_capability())
print("GPU-PACK", [p for p in ['torchao','gptqmodel','awq','llama_cpp','bitsandbytes','vllm','triton'] if importlib.util.find_spec(p)])
print("GPU-OPS", hasattr(torch,'_weight_int4pack_mm'), hasattr(torch,'_convert_weight_to_int4pack'))
api = HfApi(token=False)
ids = ['Qwen/Qwen2.5-72B-Instruct-AWQ','Qwen/Qwen2.5-32B-Instruct-AWQ','Qwen/Qwen3-4B-AWQ']
metadata = {}
for rid in ids:
    try:
        info = api.model_info(rid,files_metadata=True,token=False)
        cfg = requests.get('https://huggingface.co/'+rid+'/resolve/'+info.sha+'/config.json',timeout=20).json()
        metadata[rid] = (info,cfg)
        print("GPU-PIN",rid,info.sha,round(sum(x.size or 0 for x in info.siblings)/1e9,2),cfg.get('quantization_config'),cfg.get('model_type'))
    except Exception as e:
        print('GPU-MISS',rid,type(e).__name__,str(e)[:90])
print('GPU-PRECHECK-END')
