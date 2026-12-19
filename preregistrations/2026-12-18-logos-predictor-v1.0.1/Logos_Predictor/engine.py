"""Frozen Logos transfer experiment. Standard library, Python 3.11+."""
import argparse, collections, hashlib, itertools, json, math, re, subprocess
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REV = 'db6c5c9b46b8f39346f10915ddb1a70dcd429901'
BASE = '9e9a34fb4a62b2f5a11dad5e81675304de8a9387'
RULES = {
    'creation': ([1254,3335], 'T(k) = 2701 + complete verse'),
    'building': ([68,1129,3245,5553,6697], 'proper whole-word prefix = T(k), odd k >= 5'),
    'healing': ([7495,4832], 'at least one complete word scores 6, 28 or 496')
}
VALUES = dict(zip('אבגדהוזחטיכלמנסעפצקרשת', [*range(1,10),*range(10,100,10),100,200,300,400]))
VALUES.update({x:VALUES[y] for x,y in zip('ךםןףץ','כמנפצ')})

def digest(b):
    return hashlib.sha256(b).hexdigest()

def check(ok, why):
    if not ok:
        raise ValueError(why)

def triangle(n):
    d = math.isqrt(8*n+1)
    return (d-1)//2 if d*d == 8*n+1 else 0

def features(scores):
    prefixes = list(itertools.accumulate(scores))
    return (bool(triangle(2701+prefixes[-1])),
            any(k>=5 and k%2 for k in map(triangle,prefixes[:-1])),
            bool({6,28,496}.intersection(scores)))

def parse(raw):
    for v in ET.fromstring(raw).iterfind('.//{*}verse'):
        key = v.attrib['osisID']
        scores, ids, size = [], set(), 0
        for w in v.findall('./{*}w'):
            letters = [VALUES[c] for c in ''.join(w.itertext()) if c in VALUES]
            if not letters:
                continue
            size += len(letters)
            scores.append(sum(letters))
            ids.update(map(int,re.findall(r'\d+',w.get('lemma',''))))
        check(scores, 'Empty verse '+key)
        yield key,size,tuple(bool(ids.intersection(r[0])) for r in RULES.values()),features(scores),scores

def git(folder,*args):
    return subprocess.check_output(['git','--no-replace-objects','-C',str(folder),*args])

def corpus(folder):
    names = git(folder,'ls-tree','-r','--name-only',REV,'wlc/').decode().splitlines()
    files = [f for f in names if f != 'wlc/VerseMap.xml' and re.fullmatch(r'wlc/[1-3]?[A-Z][A-Za-z]+\.xml',f)]
    check(len(files)==39 and {'wlc/Gen.xml','wlc/Ps.xml'}<=set(files),'Check book manifest')
    rows, hashes = {}, {}
    for name in sorted(set(files)-{'wlc/Gen.xml','wlc/Ps.xml'}):
        raw=git(folder,'show',REV+':'+name)
        hashes[name]=digest(raw)
        before=len(rows)
        for key,n,m,f,_ in parse(raw):
            check(key not in rows and key.split('.')[0]==Path(name).stem,'Book or verse mismatch '+key)
            rows[key]=(n,m,f)
        check(len(rows)>before,'No verses in '+name)
    return rows,hashes

def tail(groups,obs):
    # Independent draws within strata, without replacement. Retain exact mass at >= obs.
    mass=[1]
    for n,a,b in groups:
        if not a or not b:
            continue
        choices=[(j,math.comb(b,j)*math.comb(n-b,a-j))
                 for j in range(max(0,a+b-n),min(a,b)+1)]
        nxt=[0]*(min(obs,len(mass)-1+choices[-1][0])+1)
        for i,p in enumerate(mass):
            for j,q in choices:
                nxt[min(i+j,obs)] += p*q
        mass=nxt
    return F(mass[obs],sum(mass)) if len(mass)>obs else F(0)

def evaluate(rows):
    out={}
    for i,label in enumerate(RULES):
        groups=collections.defaultdict(lambda:[0,0,0])
        hits=[]
        for key,(size,markers,flags) in rows.items():
            g=groups[key.split('.')[0],(size-1)//20]
            g[0]+=1
            g[1]+=markers[i]
            g[2]+=flags[i]
            if markers[i] and flags[i]:
                hits.append(key)
        obs=len(hits)
        expected=sum((F(a*b,n) for n,a,b in groups.values()),F(0))
        p=tail(groups.values(),obs)
        ok=expected>0 and obs>=3 and obs>=2*expected and 3*p<=F(1,20)
        out[label]=dict(marked=sum(g[1] for g in groups.values()),feature=sum(g[2] for g in groups.values()),
                        observed=obs,expected=float(expected),ratio=float(obs/expected) if expected else None,
                        upper_tail=float(p),bonferroni=min(1,float(3*p)),passed=ok,verses=sorted(hits))
    return out

def plan():
    n=triangle(13041)
    m=(n-1)//2
    return dict(source=REV,baseline=BASE,rules=RULES,geometry=dict(rows=n,missing=m*(m+1)//2,
                repairs=[[m+2,2],[m+2,m+1]]),
                sha256={f:digest((ROOT/f).read_bytes()) for f in ['engine.py','protocol.md','test_engine.py']})

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest='action',required=True)
    sub.add_parser('plan')
    run=sub.add_parser('score')
    run.add_argument('morphhb')
    run.add_argument('lock_sha256')
    run.add_argument('output',type=Path)
    a=p.parse_args()
    frozen=json.dumps(plan(),indent=2,sort_keys=True)+'\n'
    if a.action=='plan':
        print(frozen,end='')
        return
    lock=(ROOT/'forecast.json').read_bytes()
    check(digest(lock)==a.lock_sha256 and lock==frozen.encode(),'Forecast or code changed')
    check(not a.output.exists(),'Choose a new report path')
    rows,hashes=corpus(a.morphhb)
    results=evaluate(rows)
    report=dict(lock=a.lock_sha256,source=REV,inputs=hashes,verses=len(rows),tests=results,
                all_three_pass=all(v['passed'] for v in results.values()))
    with a.output.open('x',encoding='utf8') as f:
        json.dump(report,f,ensure_ascii=False,indent=2)
    print(json.dumps(report['tests'],indent=2))

if __name__=='__main__':
    main()
