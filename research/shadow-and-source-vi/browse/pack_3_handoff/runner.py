import zipfile, random
def archive_pack(base,label):
    output=base.parent/(base.name+'_'+label+'.zip')
    with zipfile.ZipFile(output,'x',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
        for p in sorted(base.rglob('*')):
            if p.is_file():
                z.write(p,p.relative_to(base.parent))
    print('ARCHIVE',output.name,filehash(output),output.stat().st_size,flush=True)
    return output

def make_lock(pack,protocol,plan,source,models):
    base=work/pack
    base.mkdir()
    noclobber(base/'PROTOCOL.md',(protocol.strip()+'\n').encode())
    noclobber(base/'plan.json',canon(plan))
    for name,src in source.items():
        noclobber(base/name,src.encode())
    for name in ('GPU.txt','packages.txt','environment.json'):
        noclobber(base/name,(snapshot/name).read_bytes())
    noclobber(base/'unscored.json',(work/'unscored.json').read_bytes())
    assert filehash(archive)=='f34ded9629b9426013b9540d248baf5c85c8b7298318b80c4b7091d17b0188d4'
    assert (snapshot/'packages.txt').read_text().splitlines()==sorted({d.metadata['Name']+'=='+d.version for d in md.distributions() if d.metadata['Name']},key=str.lower)
    assert all(pending[r].result()[1]['sha']==pins[r] for r in models)
    frozen={'version':1,'name':pack,'frozen_at':utc(),'environment_zip_sha256':filehash(archive),
            'baseline_zip_sha256':'4ef7de720a40eb3ebe0b4bf1884ae6c2ce7e171c333e4b5674c40c72e6dd505c',
            'baseline_freeze_sha256':'931088c44c81841f2c641a8d2c674884d8a78d287902f0bf5575fd809bf7f8d6',
            'baseline_policy':'historical comparator only',
            'runtime':dict(torch=str(torch.__version__),cuda=torch.version.cuda,device=torch.cuda.get_device_name(),
                           gpu_count=torch.cuda.device_count(),context=2048,batch_size=1,model_seed=501,
                           decoding='greedy single constrained action per forward pass',kv_cache=False,
                           cross_call_memory=False,thinking=False,activation='bfloat16',
                           engine='PyTorch SDPA with AWQ GEMM weights repacked to aten int4pack, no remote code',
                           model_order=models,clock='perf_counter_ns, synchronized CUDA'),
            'models':[pending[r].result()[1] for r in models],
            'inputs':{p.name:filehash(p) for p in sorted(base.glob('*'))}}
    noclobber(base/'manifest.json',canon(frozen))
    root=filehash(base/'manifest.json')
    noclobber(base/'manifest.sha256',(root+'  manifest.json\n').encode())
    print('FROZEN',pack,root,utc(),flush=True)
    return base,root

def verify_lock(base,root):
    assert filehash(base/'manifest.json')==root
    lock=json.loads((base/'manifest.json').read_bytes())
    assert all(filehash(base/n)==h for n,h in lock['inputs'].items())
    assert torch.cuda.get_device_name()==lock['runtime']['device']
    assert all(pending[m['id']].result()[1]==m for m in lock['models'])
    return lock,json.loads((base/'plan.json').read_bytes())

def launch_pack(base,root,fixture,one_model):
    lock,plan=verify_lock(base,root)
    noclobber(base/'start.json',canon(dict(started=utc(),manifest_sha256=root)))
    cases=fixture(base,plan)
    for mi,rid in enumerate(lock['runtime']['model_order']):
        verify_lock(base,root)
        engine=open_model(rid,pending[rid].result()[0])
        smoke_result=smoke(engine)
        key=Ed25519PrivateKey.generate()
        pub=key.public_key()
        block=base/f'block_{mi}'
        block.mkdir()
        noclobber(block/'start.json',canon(dict(model=rid,started=utc(),public=pub.public_bytes_raw().hex(),
                                           warmup=smoke_result,manifest_sha256=root)))
        with (block/'observations.jsonl').open('xb') as log:
            for i,row in enumerate(one_model(engine,cases,plan,key,pub),1):
                log.write(canon(dict(index=i,model=rid,**row))+b'\n')
                log.flush()
                if i%100==0: print('RECORDED',rid,i,utc(),flush=True)
        assert i==len(plan['order'][rid])
        noclobber(block/'closed.json',canon(dict(closed=utc(),count=i,peak_bytes=torch.cuda.max_memory_allocated(),
                events_sha256=filehash(block/'observations.jsonl'),start_sha256=filehash(block/'start.json'))))
        del engine,key
        gc.collect()
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
    noclobber(base/'closed.json',canon(dict(closed=utc(),manifest_sha256=root,
        files={str(p.relative_to(base)):filehash(p) for p in base.rglob('*') if p.is_file()})))
    print('SEALED',base.name,filehash(base/'closed.json'),flush=True)
    return archive_pack(base,'results')

def fixtures1(base,plan):
    bank={}
    root=base/'fixtures'
    for pair,c in plan['cases'].items():
        targets=build_case(root/pair,pair,c)
        assert classify([abstract(t,observe(t)[0]) for t in targets])==c['expected']
        bank[pair]=targets
    return bank

def block1(engine,bank,plan,key,pub):
    order=plan['order'][engine.rid]
    held={}
    for pair,arm in order:
        if arm in ('S','C'):
            c=plan['cases'][pair]
            held[pair,arm]=preserve(bank[pair],c['run']+arm,arm,c['control'],c['point'],key,pub)
    for pair,arm in order:
        c=plan['cases'][pair]
        yield dict(pair=pair,arm=arm,**trial(engine,bank[pair],c['run']+arm,arm,held.get((pair,arm)),pub))
