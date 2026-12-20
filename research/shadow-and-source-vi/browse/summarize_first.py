"""Supplementary accounting for the frozen scaling pack, including valid records that aged in a queue."""
import csv,json,collections,statistics,sys
from pathlib import Path
from statistics import mean, median
from verify import load, verify1, export, write_csv, contrasts
base=Path('pack_1_scaling')
out=Path('pack_1_scaling_analysis')
def stats(rows):
    by_model=list(dict.fromkeys(x['model'] for x in rows))
    gates=[];age_rows=[];pairs=[]; repeated=[];tally=[]
    for key in by_model:
        lookup={(x['pair'],x['arm']):x for x in rows if x['model']==key}
        ids=sorted({x for x,_ in lookup})
        def arm(a): return [lookup[i,a] for i in ids]
        def sm(a,k): return sum(x[k] for x in arm(a))
        def reduction(k):
            return 100*(1-sm('S',k)/sm('R',k)) if sm('R',k) else None
        tok=reduction('total_tokens'); follow=reduction('queries')
        gates.append(dict(model=key,zero_wrong_s=not sm('S','wrong_approval'),
                       zero_wrong_c=not sm('C','wrong_approval'),controls=not sm('C','invalid_accepted'),
                       accuracy=sm('S','correct')>=sm('R','correct'),token_gate=tok is not None and tok>=25,
                       query_gate=follow is not None and follow>=30,tokens_pct=tok,queries_pct=follow))
        print('Targets',key,gates[-1])
        for a in 'RPSC':
            conf=collections.Counter((x['expected'],x['decision']) for x in arm(a))
            for t in 'PFH':
                tally.append(dict(model=key,arm=a,expected=t,**{v:conf[t,v] for v in 'PFH'}))
        for i in ids:
            g={a:lookup[i,a] for a in 'RPSC'}
            m=dict(model=key,pair=i,depth=g['R']['depth'],kind=g['R']['kind'],truth=g['R']['expected'])
            for a in 'RPSC':
                for k in ('decision','index','total_tokens','queries','total_reads','wall_ms','correct','any_expiration','max_age_seconds'):
                    m[a+'_'+k]=g[a][k]
            for a in 'RP':
                for k in ('total_tokens','queries','total_reads','wall_ms','correct'):
                    m[a+'_minus_S_'+k]=g[a][k]-g['S'][k]
            pairs.append(m)
        for a in ('S','C'):
            for aged in (0,1):
                group=[x for x in arm(a) if x['any_expiration']==aged]
                if not group:continue
                row=dict(model=key,arm=a,expired=aged,n=len(group),
                        total_expired=sum(x['legitimate_expirations'] for x in group),
                        max_age=max(x['max_age_seconds'] for x in group),
                        correct=sum(x['correct'] for x in group),
                        wrong_approval=sum(x['wrong_approval'] for x in group),
                        invalid_accepted=sum(x['invalid_accepted'] for x in group),
                        distinct_from_auto=sum(lookup[x['pair'],'P']['decision']!=x['decision'] for x in group))
                for c in 'RP'+a:
                    for k in ('total_tokens','queries','total_reads','wall_ms'):
                        row[c+'_'+k]=mean(lookup[x['pair'],c][k] for x in group)
                age_rows.append(row)
                print('Timing stratum',key,a,aged,len(group),round(row['max_age'],2),row['correct'],row['distinct_from_auto'])
        for d in (1,3,5,10):
            for a in 'RPSC':
                rr=[r for r in arm(a) if r['depth']==d]
                repeated.append(dict(model=key,depth=d,arm=a,distinct_starts=len(set(r['kind'] for r in rr)),
                                correct=sum(r['correct'] for r in rr),unsupported=sum(r['unsupported'] for r in rr),
                                median_wall_ms=median(r['wall_ms'] for r in rr),max_wall_ms=max(r['wall_ms'] for r in rr)))
    for name,ls in [('gates',gates),('pairs',pairs),('outcomes',tally),('timing_strata',age_rows),('depths',repeated)]:
        if name=='timing_strata':
            for r in ls:
                for col in set(k for a in ls for k in a):r.setdefault(col,None)
        write_csv(out/(name+'.csv'),ls)
if __name__=='__main__':
    rows=verify1(base)
    export(base,rows,[('R','S'),('P','S'),('R','P'),('C','S')])
    stats(rows)
