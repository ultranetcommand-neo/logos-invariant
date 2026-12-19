"""Recover an anonymous cycle from five scalar readings, five lengths and one bit."""
import csv, sys, json
from collections import Counter
from decimal import Decimal as D
from itertools import combinations, permutations
from pathlib import Path

HERE=Path(__file__).resolve().parent
TOL=D('1e-12')

def canonical(xs):
    j=xs.index(min(xs))
    return tuple(xs[j:]+xs[:j])

def jumps(p):
    return [b-a for a,b in zip(p,p[1:]+p[:1])]

def signature(ds,decimals):
    # Compute a bit on the full-precision source BEFORE rounding the magnitudes.
    v=sorted(ds,key=abs)
    assert abs(v[-1])>abs(v[-2])
    return sorted(abs(x) if decimals is None else round(abs(x),decimals) for x in v),v[-1]>0

def decode(readings,lengths,bit,decimals):
    """Input has no node names, no return edge, no order and no edge identities."""
    lo,*rest=sorted(readings)
    survivors=[];oriented=[]
    for tail in permutations(rest):
        p=(lo,)+tail
        cand,flag=signature(jumps(p),decimals)
        if all(abs(x-y)<=TOL for x,y in zip(cand,sorted(lengths))):
            survivors.append(p)
            if bit==flag:
                oriented.append(p)
    return survivors,oriented

def run():
    assert __debug__
    rows=list(csv.DictReader((HERE/'data/profiles.csv').open(encoding='utf8')))
    out=[];alt=0
    for r in rows:
        # Grading alone uses the authors' ordering. The decoder gets sorted values.
        values=tuple(D(r[key]) for key in 'ABCDE')
        truth=canonical(values)
        d=[D(r[s]) for s in ('AB','BC','CD','DE','EA')]
        pair_lengths=sorted(abs(x-y) for x,y in combinations(values,2))
        gap=min(b-a for a,b in zip(pair_lengths,pair_lengths[1:]))
        assert gap>2*TOL
        ans={'profile':r['profile'],'panel':r['panel'],'minimum_separation':str(gap)}
        for digits,suffix in [(None,'raw'),(2,'2dp'),(1,'1dp')]:
            distances,bit=signature(d,digits)
            a,b=decode(sorted(values),distances,bit,digits)
            assert truth in b
            if digits is None:
                assert set(a)=={truth,canonical(truth[::-1])} and b==[truth]
            ans['unsigned_'+suffix]=len(a)
            ans['with_bit_'+suffix]=len(b)
        out.append(ans)
        for tail in permutations(sorted(values)[1:]):
            source=(min(values),)+tail
            lengths,flag=signature(jumps(source),None)
            cand,correct=decode(sorted(values),lengths,flag,None)
            assert len(cand)==2 and correct==[source]
            alt+=1
    # Distinct readings do not guarantee distinct distances.
    toy1=(0,1,2,4,3);toy2=(0,2,3,4,1)
    assert sorted(jumps(toy1))==sorted(jumps(toy2)) and toy1!=toy2
    return out,alt

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    rows,n=run()
    result=HERE/'data/direction.csv'
    if '--write' in sys.argv:
        with result.open('w',newline='',encoding='utf8') as f:
            w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
            w.writeheader();w.writerows(rows)
    observed=list(csv.DictReader(result.open(encoding='utf8')))
    assert observed==[{k:str(v) for k,v in r.items()} for r in rows]
    assert n==672
    print('PASS anonymous direction recovery for',n,'profile and source combinations')
    for col in ['with_bit_raw','with_bit_2dp','with_bit_1dp']:
        print(col, sum(x[col]==1 for x in rows),'unique out of',len(rows))
