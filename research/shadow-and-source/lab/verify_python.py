"""Independent, standard-library geometry cross-check for the four supplied cases."""
from itertools import product, combinations
from collections import Counter, defaultdict
from pathlib import Path
import csv, json, math
ROOT = Path(__file__).resolve().parent / 'examples'

def check(ok, detail):
    if not ok:
        raise ValueError(detail)

def diagonal(point):
    x, y, z = point
    return (x-z, y-z)

def tilted(point):
    x, y, z = point
    return (7*x-11*y-2*z, x+y-2*z)

def grid(n):
    rays = defaultdict(list)
    for point in product(range(n), repeat=3):
        rays[diagonal(point)].append(point)
    return sorted(rays.values(), key=lambda line: line[0][::-1])

def subsets(line):
    for i in range(1, len(line)+1):
        yield from combinations(line,i)

def bits(n):
    return (n-1).bit_length()

def readings(line, subset):
    positions = [line.index(p) for p in subset]
    return dict(count=len(positions),near=min(positions),far=max(positions))

def decode(lines, masks):
    check(len(masks)==len(lines), "wrong ray count")
    selected=[]
    for m,line in zip(masks,lines):
        check(type(m) is int and 0<m<2**len(line), "bad mask")
        selected.append(tuple(p for i,p in enumerate(line) if m//(2**i)%2))
    return selected

def matches(lines, data, keys):
    allowed=[]
    image = {tuple(map(int,s.split(','))) for s in data.get("tilt",[])}
    for j,line in enumerate(lines):
        target = image.intersection(map(tilted,line))
        pool = []
        for subset in subsets(line):
            if 'tilt' in keys and set(map(tilted,subset)) != target:
                continue
            read = readings(line,subset)
            if all(data[k][j]==read[k] for k in keys if k!='tilt'):
                pool.append(subset)
        check(bool(pool),"inconsistent ray")
        allowed.append(pool)
    return allowed

def audit(path):
    rec=json.loads(path.read_bytes())
    check(rec["n"]==4 and rec['version']=='shadow-source-v1','unexpected fixture version')
    lines=grid(4)
    order=rec['order']
    check(len(rec['stages'])==len(order)+1,'bad stage count')
    for i,stage in enumerate(rec['stages']):
        pools=matches(lines, rec['data'], order[:i])
        count=math.prod(len(pool) for pool in pools)
        lo=sum(min(map(len,pool)) for pool in pools)
        hi=sum(max(map(len,pool)) for pool in pools)
        check(stage==dict(after=order[i-1] if i else 'shadow',count=str(count),
                         min=lo,max=hi,bits=bits(count)), "bad stage")
    # Only after inference, compare permitted patterns against the answer and the attempt.
    src=decode(lines,rec['source'])
    trial=decode(lines,rec['attempt'])
    for a,b,pool in zip(src,trial,pools):
        check(a in pool and b in pool,'source or attempt does not fit')
    check([list(p) for line in src for p in line]==rec['points'],'points')
    check(rec['trialMatch']==(src==trial),'wrong verdict')
    check(rec['recovered']==(rec['source'] if count==1 else None),'wrong recovery')
    if 'tilt' in order:
        expected=sorted('%d,%d'%tilted(p) for ray in src for p in ray)
        check(rec['data']['tilt']==expected,'wrong second image')
    print(path.name, "possible",count,"points",lo,hi,"match",src==trial)

def main():
    for n in [2,3,4]:
        lines=grid(n)
        c=math.prod(2**len(line)-1 for line in lines)
        check(c==[3,5103,937852533135][n-2],'geometry count')
        check(len({tilted(p) for line in lines for p in line})==n**3,'tilt collision')
        print(n,"sites per edge",dict(sorted(Counter(map(len,lines)).items())),c,bits(c),"bits")
    # Independent cross-product test for the second direction.
    sites=list(product(range(4),repeat=3))
    check(len({(2*x-4*y,3*x-4*z) for x,y,z in sites})==64,'second direction')
    # A boundary test beyond the sizes supported by the interactive lab.
    sites5=set(product(range(5),repeat=3))
    left=sites5-{(0,0,0)}
    right=sites5-{(4,2,3)}
    check(left!=right and len(left)==len(right)==124,'side-five examples')
    for view in [diagonal,tilted]:
        check(set(map(view,left))==set(map(view,right)),'side-five image mismatch')
    print("Boundary check - two different 124-point sources on side five share both images.")
    for p in sorted(ROOT.glob('0*.json')):
        audit(p)
    check(len(list(ROOT.glob('0*.json')))==4,'expected 4 fixtures')
    with (ROOT/'dimensions.csv').open(encoding='utf-8') as f:
        rows = list(csv.reader(f))[1:]
    pairs=set()
    for row in rows:
        n,d,full,h,hidden,*tail=map(int,row)
        pairs.add((n,d))
        # Exact ray counts by inclusion-exclusion on min=0 and max=n-k.
        counts=[(n-k+1)**d-2*(n-k)**d+max(n-k-1,0)**d if k<=n else 0 for k in range(1,5)]
        options=math.prod((2**k-1)**g for k,g in enumerate(counts,1))
        check(tail==counts+[bits(options)],'length distribution')
        check(full==n**d and h==sum(counts) and hidden==full-h==(n-1)**d,'dimension table')
    check(len(rows)==33 and pairs==set(product(range(2,5),range(2,13))),'dimension coverage')
    print('PASS - 4 trials and 33 dimension rows. This is a geometry check, not a full file validator.')

if __name__=='__main__':
    main()
