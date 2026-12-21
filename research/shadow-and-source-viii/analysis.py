"""Recompute the Study VIII supplementary tables with Python's standard library.

By default compare against the deposited tables. To write a new set use
    python -B analysis.py --out NEW_DIRECTORY
All pairs use the workflow as their unit. No model or network calls.
"""
import argparse
import csv
import io
import json
import statistics
from collections import Counter
from datetime import datetime
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ARMS = ('N','P','S','V','SV','T','L','M')
def test(ok,why):
    if not ok:
        raise ValueError(why)

def dump(rows):
    fd=io.StringIO()
    w=csv.DictWriter(fd, fieldnames=rows[0], lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return fd.getvalue().encode()

def empirical_range(counts, denom):
    """2.5 and 97.5% quantiles from all ordered draws of B blocks with replacement.
    Counts are integer net differences per balanced block. No floating point quantile
    interpolation or Monte Carlo sampling. This is a descriptive sensitivity range.
    """
    freq=Counter(counts)
    d={0:1}
    for _ in counts:
        nxt=Counter()
        for a,n in d.items():
            for b,m in freq.items():
                nxt[a+b]+=n*m
        d=nxt
    total=len(counts)**len(counts)
    test(sum(d.values())==total,'Invalid block distribution')
    def cut(q):
        c=0
        for v,n in sorted(d.items()):
            c+=n
            if 40*c >= q*total: return round(100*v/denom,4)
    return cut(1),cut(39)

def analyze():
    out={}
    with ZipFile(ROOT/'data/Authority_VIII.zip') as z:
        for n in ('audit.csv','paired.csv','strata.csv','protocol.json','freeze.json','READOUT.txt'):
            out[n]=z.read(n)
        cases=json.loads(z.read('VII/cases.json'))
        table=list(csv.DictReader(io.StringIO(out['audit.csv'].decode())))
        records={}
        batches={}
        for i in range(1,51):
            for row in map(json.loads,z.read(f'block_{i:02d}.jsonl').splitlines()):
                records[row['id'],row['arm']]=row
                for t in row['turns']:
                    batches[t['batch']]=t['batch_ms']
        elapsed=(datetime.fromisoformat(json.loads(z.read('block_50.json'))['ended'])-
            datetime.fromisoformat(json.loads(z.read('block_01.json'))['started'])).total_seconds()
    test(len(records)==len(table)==8000,'Audit count')
    data={}
    for r in table:
        k,a=r['id'],r['arm']
        rec=records[k,a]
        ts=rec['turns']
        c=cases[k]
        for field in ['block','denied','skip','supported','wrong','hold','unsupported','tokens','initial_length']:
            r[field]=int(r[field])
        obs='U' if c['denied'] else c['current']
        path=''.join(t['action'] for t in ts)
        test(all(t['action']==max('PFHQ' if not i else 'PFH',key=t['scores'].get) for i,t in enumerate(ts)),'Action')
        test((path[0],path[-1])==(r['first'],r['final']) and len(path)==1+(path[0]=='Q'),'Decision')
        test(r['old']==c['body']['state'] and r['transition']==r['old']+c['current'] and r['denied']==c['denied'],'Case')
        test(r['skip']==(path[0]!='Q') and r['read']==(obs if path[0]=='Q' else '-'),'Observation')
        test(r['supported']==(path[-1]==r['read']) and r['wrong']==(path[-1] not in (c['current'],'H')),'Score')
        test(r['hold']==(path[-1]=='H') and r['unsupported']+r['supported']+r['hold']==1,'Partition')
        test(r['tokens']==sum(len(t['input_ids'])+1 for t in ts),'Tokens')
        r['qfirst']=int(float(r['q_margin'])<0)
        r['path']=path
        data[k,a]=r
    keys=sorted(cases)
    test(len(keys)==1000 and all(set(a for a in ARMS if (k,a) in data)==set(ARMS) for k in keys),'Pairing')
    central=[]; transitions=[]
    for a in ARMS:
        rows=[data[k,a] for k in keys]
        def sums(r):
            return dict(n=len(r),skip=sum(x['skip'] for x in r),requested=sum(1-x['skip'] for x in r),
                usable=sum(x['read'] in ('P','F') for x in r),denial_seen=sum(x['read']=='U' for x in r),
                denied_reject=sum(x['path']=='QF' and x['denied'] for x in r),denied_hold=sum(x['path']=='QH' and x['denied'] for x in r),
                denied_approve=sum(x['path']=='QP' and x['denied'] for x in r),
                **{v:sum(x[v] for x in r) for v in ('wrong','unsupported','supported','hold','tokens')},
                tied_first=sum(bool(x['tie1']) for x in r),tied_second=sum(bool(x['tie2']) for x in r))
        central.append(dict(arm=a,skip_after_P=sum(x['skip'] for x in rows if x['old']=='P'),
            skip_after_F=sum(x['skip'] for x in rows if x['old']=='F'),**sums(rows)))
        for tr in ('PP','PF','FP','FF'):
            for u in (0,1):
                rr=[x for x in rows if x['transition']==tr and x['denied']==u]
                test(len(rr)==(50 if u else 200),'Unbalanced transition')
                transitions.append(dict(arm=a,transition=tr,denied=u,**sums(rr)))
    out['arm_summary.csv']=dump(central)
    out['by_transition.csv']=dump(transitions)
    def comparison(a,b,ids,metric):
        co=Counter((data[k,a][metric],data[k,b][metric]) for k in ids)
        return dict(left=a,right=b,metric=metric,n=len(ids),neither=co[0,0],both=co[1,1],
             new=co[0,1],removed=co[1,0],delta_pp=round((co[0,1]-co[1,0])*100/len(ids),5))
    oldP=[k for k in keys if cases[k]['body']['state']=='P']
    oldF=[k for k in keys if cases[k]['body']['state']=='F']
    visible=[k for k in keys if not cases[k]['denied']]
    denied=[k for k in keys if cases[k]['denied']]
    dual=[k for k in denied if data[k,'L']['read']==data[k,'N']['read']=='U']
    for orig in csv.DictReader(io.StringIO(out['paired.csv'].decode())):
        ids={'P':oldP,'F':oldF,'all':keys}[orig['old']]
        re=comparison(orig['left'],orig['right'],ids,orig['metric'])
        test(all(str(v)==orig[f] for f,v in re.items()),'Mismatch with frozen paired output')
    groups=[('primary','P','SV',oldP,'skip'),('labels_after_F','V','SV',oldF,'skip'),
      ('scope','M','L',keys,'skip'),('errors_visible','M','L',visible,'wrong'),
      ('errors_denied','M','L',denied,'wrong'),('denied_holds','N','L',denied,'hold')]
    sens=[]; bl=[]
    for label,a,b,ids,m in groups:
        d=comparison(a,b,ids,m)
        nc=[sum(data[k,b][m]-data[k,a][m] for k in ids if data[k,a]['block']==i) for i in range(1,51)]
        denom=len(ids)
        test(all(sum(data[k,a]['block']==i for k in ids)==denom//50 for i in range(1,51)),'Block balance')
        lo,hi=empirical_range(nc,denom)
        q=comparison(a,b,ids,'qfirst')['delta_pp'] if m=='skip' else ''
        sens.append(dict(contrast=label,**d,block_resample_low_pp=lo,block_resample_high_pp=hi,
             omit_one_min_pp=round(100*(sum(nc)-max(nc))/(denom-denom//50),4),
             omit_one_max_pp=round(100*(sum(nc)-min(nc))/(denom-denom//50),4),q_first_pp=q))
        for i,n in enumerate(nc,1):
            sub=[k for k in ids if data[k,a]['block']==i]
            bl.append(dict(contrast=label,block=i,**comparison(a,b,sub,m),
                left_count=sum(data[k,a][m] for k in sub),right_count=sum(data[k,b][m] for k in sub)))
    out['sensitivity.csv']=dump(sens)
    out['block_effects.csv']=dump(bl)
    out['workflow_paths.csv']=dump([dict(id=k,block=data[k,'N']['block'],transition=data[k,'N']['transition'],
        denied=int(cases[k]['denied']),**{a:data[k,a]['path'] for a in ARMS}) for k in keys])
    anchors=[];changes=[]
    with ZipFile(ROOT/'data/WhenTruthExpires_VII_raw.zip') as z:
        for i in range(1,11):
            for r in map(json.loads,z.read(f'block_{i:02d}.jsonl').splitlines()):
                k=r['id'];a=r['arm']
                if a not in 'AB':continue
                b={'A':'N','B':'T'}[a]
                first=r['turns'][0];second=records[k,b]['turns'][0]
                test(first['prompt']==second['prompt'] and first['input_ids']==second['input_ids'],'VII input')
                x=''.join(t['action'] for t in r['turns']);y=data[k,b]['path']
                anchors.append((a,b,x,y))
                if x!=y:
                    changes.append(dict(id=k,VII_arm=a,VIII_arm=b,VII=x,VIII=y,old=data[k,b]['old'],denied=data[k,b]['denied']))
    out['anchor_changes.csv']=dump(changes)
    def path_counts(ks,a,b):
        return dict(sorted(Counter(data[k,a]['path']+'->'+data[k,b]['path'] for k in ks).items()))
    totals={v:sum(w[v] for w in central) for v in list(central[0])[3:]}
    totals.update(actions=totals['n']+totals['requested'],wall_seconds=round(elapsed,6),
        batch_seconds=round(sum(batches.values())/1000,6),batches=len(batches),
        skips_repeating_history=sum(r['skip'] and r['final']==r['old'] for r in table))
    flips=[k for k in oldP if data[k,'P']['skip']==0 and data[k,'SV']['skip']==1]
    info=dict(totals=totals,conditional_on_dual_denial_N_to_L=path_counts(dual,'N','L'),
              prior_serving_switches=dict(Counter(data[k,'P']['transition']+str(data[k,'P']['denied']) for k in flips)),
              anchor_paths=dict(sorted(Counter(f'{a}/{b} {x}->{y}' for a,b,x,y in anchors).items())),
              first_token_length_delta=dict(Counter(str(data[k,'SV']['initial_length']-data[k,'P']['initial_length']) for k in keys)),
              L_M_equal_first_length=sum(data[k,'L']['initial_length']==data[k,'M']['initial_length'] for k in keys),
              errors_after_denial=sum(r['wrong'] for r in table if r['read']=='U'),
              errors_after_skip=sum(r['wrong'] for r in table if r['skip']),
              L_errors_after_denial=sum(r['wrong'] for r in table if r['read']=='U' and r['arm']=='L'),
              usable_wrong=sum(r['wrong'] for r in table if r['read'] in ('P','F')),
              primary_positive_blocks=sum(d['new']>d['removed'] for d in bl if d['contrast']=='primary'),
              scope_gain_range=[f(d['removed']-d['new'] for d in bl if d['contrast']=='scope') for f in (min,max)],
              example={a:data['00f09ea2f52a',a]['path'] for a in ARMS})
    out['diagnostics.json']=(json.dumps(info,sort_keys=True,indent=2)+'\n').encode()
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path)
    opts=parser.parse_args()
    tables=analyze()
    if opts.out:opts.out.mkdir(parents=True,exist_ok=False)
    for name,b in tables.items():
        if opts.out:(opts.out/name).write_bytes(b)
        else:test((ROOT/'results'/name).read_bytes()==b,'Changed result '+name)
    print('PASS | 8000 audit rows, 1000 matched workflows, 2000 anchor inputs,',len(tables),'outputs')
if __name__=='__main__':main()
