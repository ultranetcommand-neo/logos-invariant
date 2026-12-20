# Read-only model data. Lock revisions and validate every downloaded weight shard.
from huggingface_hub import hf_hub_download
from huggingface_hub.utils import disable_progress_bars
from concurrent.futures import ThreadPoolExecutor
import time, shutil
disable_progress_bars()
pins = {'Qwen/Qwen2.5-72B-Instruct-AWQ':'698703eae6604af048a3d2f509995dc302088217',
        'Qwen/Qwen2.5-32B-Instruct-AWQ':'5c7cb76a268fc6cfbb9c4777eb24ba6e27f9ee6c',
        'Qwen/Qwen3-4B-AWQ':'74d4bd2bd4bff9cafc9345221320bffb08b406a3'}
work = Path('/content/scaling_'+stamp)
work.mkdir(exist_ok=True)
def filehash(path):
    with open(path,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def prepare(rid):
    info,cfg=metadata[rid]
    assert info.sha==pins[rid]
    inventory={}
    for f in info.siblings:
        name=f.rfilename
        if '/' in name or not name.endswith(('.safetensors','.json','.txt','.jinja')):
            continue
        for attempt in range(3):
            try:
                path=Path(hf_hub_download(repo_id=rid,filename=name,revision=info.sha,token=False))
                break
            except Exception:
                if attempt==2: raise
                time.sleep(3)
        assert path.stat().st_size == f.size
        h=filehash(path)
        if name.endswith('.safetensors'):
            assert f.lfs is not None and f.lfs.sha256==h
        inventory[name]={'sha256':h,'bytes':f.size}
    assert any(x.endswith('.safetensors') for x in inventory)
    out={'id':rid,'sha':info.sha,'files':inventory,'quantization':cfg['quantization_config']}
    (work/(rid.split('/')[-1]+'.json')).write_text(json.dumps(out,sort_keys=True,indent=2))
    return path.parent,out
pool=ThreadPoolExecutor(2)
pending={rid:pool.submit(prepare,rid) for rid in [ids[2],ids[0],ids[1]]}
print('Pinned tensor downloads queued. Zero scored calls.')
