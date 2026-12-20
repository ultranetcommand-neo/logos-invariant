"""Replay logged decisions, signed receipts, file transformations and schedule without a GPU."""
import csv,statistics,sys,hashlib,math,io,zipfile
from pathlib import Path
import json,random,importlib.util
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from scipy.stats import t as student
from jobs import *

def require(test,msg):
    if not test: raise ValueError(msg)

def load(p):
    return json.loads(p.read_bytes())
def fhash(p):
    return digest_bytes(p.read_bytes())

def prompt_matches(t,rid,msg):
    rendered='<|im_start|>system\n'+SYSTEM+'<|im_end|>\n<|im_start|>user\n'+msg+'<|im_end|>\n<|im_start|>assistant\n'
    if 'Qwen3-' in rid:
        rendered+='<think>\n\n</think>\n\n'
    return t['prompt']==rendered

def write_csv(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
def unlock(base):
    pre=base.parent/'frozen'/base.name
    lock=load(base/'manifest.json')
    root=fhash(base/'manifest.json')
    start=load(base/'start.json')
    closed=load(base/'closed.json')
    require(start['manifest_sha256']==closed['manifest_sha256']==root==fhash(pre/'manifest.json'),'manifest')
    require(lock['name']==base.name and fhash(Path('jobs.py'))==lock['inputs']['jobs.py'],'jobs.py')
    require((base/'manifest.sha256').read_text().strip()==root+'  manifest.json','recorded digest')
    env=base.parent/'E05_environment_20261220T064530261151Z.zip'
    require(fhash(env)==lock['environment_zip_sha256'],'environment')
    with zipfile.ZipFile(env) as z:
        for n in z.namelist():
            require(z.read(n)==(base/n).read_bytes()==(base.parent/'environment'/n).read_bytes(),'snapshot')
    for label,source in [('prerun',pre),('results',base)]:
        with zipfile.ZipFile(base.parent/(base.name+'_'+label+'.zip')) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()) and names=={str(p.relative_to(source.parent).as_posix()) for p in source.rglob('*') if p.is_file() and '__pycache__' not in p.parts},'archive contents')
            for n in names:
                require(z.read(n)==(source.parent/n).read_bytes(),'archive bytes '+n)
    for name,h in lock['inputs'].items():
        require(fhash(base/name)==h==fhash(pre/name),name)
    for name,h in closed['files'].items():
        require(fhash(base/name)==h,name)
    require(lock['frozen_at']<=start['started']<=closed['closed'],'ordering')
    plan=load(base/'plan.json')
    return lock,plan,root

def check_model(base,k,rid,root,plan):
    b=base/f'block_{k}'
    st=load(b/'start.json')
    cl=load(b/'closed.json')
    require(st['manifest_sha256']==root and st['model']==rid,'model')
    require(cl['start_sha256']==fhash(b/'start.json') and cl['events_sha256']==fhash(b/'observations.jsonl'),'closed')
    key=Ed25519PublicKey.from_public_bytes(bytes.fromhex(st['public']))
    require(load(base/'start.json')['started']<=st['started']<=cl['closed']<=load(base/'closed.json')['closed'],'block order')
    rows=[json.loads(l) for l in (b/'observations.jsonl').read_bytes().splitlines()]
    require(len(rows)==cl['count']==len(plan['order'][rid]),'run count')
    tokens=st['warmup']['tokens']
    for i,(row,assignment) in enumerate(zip(rows,plan['order'][rid]),1):
        require(row['index']==i and row['model']==rid and [row['pair'],row['arm']]==assignment,'order')
        for t in row['turns']:
            require(t['action']==max((a for a in 'PFHQ' if a in t['logits']),key=t['logits'].get),'greedy choice')
            require(t['input_tokens']==len(t['input_ids']) and t['output_tokens']==1 and tokens[t['action']]==t['output_id'],'token counts')
            require(0<t['elapsed_ms'] and all(math.isfinite(s) for s in t['logits'].values()),'invalid call')
    return key,rows

def verify1(base):
    lock,plan,root=unlock(base)
    models=lock['runtime']['model_order']
    require(schedule(models)==plan,'plan replay')
    targets={}
    for pair,c in plan['cases'].items():
        ts=[]
        for i in range(c['depth']):
            p=base/'fixtures'/pair/f"{i+1}.{FORMATS[(i+c['first'])%5]}"
            actual=decode_file(p)[0]
            goal=c['values'][:i+1]
            intended=goal.copy()
            if i>=c['point']:
                if c['kind'] in ('old','hidden-old'): intended.pop(c['point'])
                if c['kind']=='other': intended[c['point']]='alternate-'+intended[c['point']]
            require(actual==intended,'fixture content')
            ts.append(dict(path=p,stage=i+1,expected=digest_bytes(canon(goal)),
                           denied=i==c['point'] and c['kind'].startswith('hidden')))
        require(classify([abstract(t,observe(t)[0]) for t in ts])==c['expected'],'fixture label')
        targets[pair]=ts
    seen=set()
    data=[]
    for k,rid in enumerate(models):
        key,rows=check_model(base,k,rid,root,plan)
        for r in rows:
            pair,arm=r['pair'],r['arm']
            c=plan['cases'][pair]
            d=c['depth']
            require(r['execution']==c['run']+arm,'run')
            state=['?']*d
            asked=set()
            events=list(r['events'])
            def consume(i,kind):
                e=events.pop(0)
                target=targets[pair][i]
                obs,size,_=observe(target)
                require(e['kind']==kind and e['stage']==i and e['actual_observation']==obs and e['artifact_bytes']==size,'sensor')
                need=binding(r['execution'],target)
                mark='live'
                expected=obs
                if kind=='saved':
                    rec=e['record']
                    require(e['body']==rec['body'],'binding')
                    key.verify(bytes.fromhex(rec['signature']),canon(rec['body']))
                    require(rec['signature'] not in seen,'duplicate signature')
                    seen.add(rec['signature'])
                    mark=gate(key,rec,need,e['verified_at'])
                    if arm=='C' and i==c['point']:
                        require(mark==('age' if c['control']=='expired' else 'binding'),'control gate')
                        expected=need['expected']
                    else:
                        require(mark in ('valid','age'),'unexpected signature or binding error')
                        age=e['verified_at']-rec['body']['issued_ns']
                        require((0<=age<=600_000_000_000)==(mark=='valid'),'unexpected expiry classification')
                else:
                    require(all(e['body'][key]==v for key,v in need.items()),'live binding')
                require(e['body']['observed']==expected and e['validation']==mark,'reported check')
                value=abstract(target,expected) if mark in ('live','valid') else '?'
                require(value==e['state'],'reported state')
                state[i]=value
            if arm!='R':
                for i in range(d): consume(i,'auto' if arm=='P' else 'saved')
            for j,t in enumerate(r['turns']):
                require(j<=d and prompt_matches(t,rid,question(state,d-j)),'prompt')
                require(set(t['logits'])==set('PFHQ' if j<d else 'PFH'),'actions')
                if t['action']=='Q':
                    i=next_index(state,asked);asked.add(i);consume(i,'follow')
                else:require(j==len(r['turns'])-1,'extra decision')
            require(not events and state==r['final_state'] and t['action']==r['decision'] and t['action']!='Q','final')
            m=metrics(r,c)
            legitimate=[e for e in r['events'] if e['kind']=='saved' and not (
                        arm=='C' and e['stage']==c['point'])]
            m['legitimate_expirations']=sum(e['validation']=='age' for e in legitimate)
            m['any_expiration']=int(m['legitimate_expirations']>0)
            m['max_age_seconds']=max(((e['verified_at']-e['body']['issued_ns'])/1e9
                                       for e in legitimate),default=0)
            require(m['wall_ms']==m['upstream_ms']+m['audit_ms'] and m['wall_ms']+.01>=m['inference_ms']+m['observer_ms'],'time')
            data.append(dict(model=rid,pair=pair,arm=arm,index=r['index'],depth=d,kind=c['kind'],
                             expected=c['expected'],decision=r['decision'],**m))
    print('Pack 1 verified',len(data),'audits',len(seen),'signatures',sum(x['model_calls'] for x in data),'model calls')
    return data

def contrasts(rows,pairs,fields):
    result=[]
    for model in dict.fromkeys(row['model'] for row in rows):
        for depth in [0]+sorted(set(r['depth'] for r in rows)):
            group={(r['pair'],r['arm']):r for r in rows if r['model']==model and (not depth or r['depth']==depth)}
            for a,b in pairs:
                ids=sorted({s for s,arm in group if arm==a})
                for key in fields:
                    x=[group[s,a][key] for s in ids];y=[group[s,b][key] for s in ids]
                    d=[l-r for l,r in zip(x,y)]
                    n=len(d)
                    margin=float(student.ppf(.975,n-1))*statistics.stdev(d)/math.sqrt(n)
                    result.append(dict(model=model,depth=depth or 'all',comparison=a+'-'+b,n=n,metric=key,
                        first=mean(x),second=mean(y),delta=mean(d),lo=mean(d)-margin,hi=mean(d)+margin,
                        reduction_pct=100*mean(d)/mean(x) if mean(x) else None))
    return result

def export(base,rows,pairs):
    out=base.parent/(base.name+'_analysis')
    out.mkdir(exist_ok=True)
    write_csv(out/'audits.csv',rows)
    keys=list(rows[0])
    fields=keys[keys.index('input_tokens'):]
    write_csv(out/'paired_differences.csv',contrasts(rows,pairs,fields))
    avg=[]
    for model in dict.fromkeys(r['model'] for r in rows):
        for d in [0]+sorted(set(x['depth'] for x in rows)):
            for arm in sorted(set(x['arm'] for x in rows)):
                chosen=[r for r in rows if r['model']==model and r['arm']==arm and (d==0 or r['depth']==d)]
                if not chosen:continue
                rec=dict(model=model,depth=d or 'all',arm=arm,n=len(chosen),**{m:mean(r[m] for r in chosen) for m in fields})
                avg.append(rec)
                if not d:
                    print(model.split('/')[1],arm,len(chosen),*[round(rec[x],3) for x in ['correct','wrong_approval','wrong_rejection','unnecessary_hold','unsupported','total_tokens','queries','total_reads','wall_ms']])
    write_csv(out/'means.csv',avg)
    print('Header: model, arm, n, accuracy, false pass, false fail, extra hold, unsupported, tokens, followup, all reads, ms')

if __name__=='__main__':
    base=Path('pack_1_scaling')
    export(base,verify1(base),[('R','S'),('P','S'),('R','P'),('C','S')])
