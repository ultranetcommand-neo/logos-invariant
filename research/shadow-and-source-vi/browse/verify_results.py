"""Offline replay of all logged trials. No model, network access or GPU required."""
import csv,hashlib,math,os,sys,json,tempfile,contextlib,io
from pathlib import Path
sys.dont_write_bytecode=True
import verify as v
import summarize_first as one
import summarize_second as two
import summarize_third as three

def files():
    paths=set()
    for line in Path('MANIFEST.sha256').read_text(encoding='utf8').splitlines():
        h,n=line.split('  ',1)
        v.require(n not in paths and Path(n).is_file() and v.fhash(Path(n))==h,'file hash '+n)
        paths.add(n)
    print('Checked',len(paths),'file hashes')
    return paths

def compare(x,y):
    if x==y:return True
    try:return math.isclose(float(x),float(y),rel_tol=1e-10,abs_tol=1e-10)
    except ValueError:return False

def check_table(p):
    q=Path(p.parent.name)/p.name
    with p.open(encoding='utf-8-sig',newline='') as f,q.open(encoding='utf-8-sig',newline='') as g:
        a=list(csv.DictReader(f));b=list(csv.DictReader(g))
    v.require(a and len(a)==len(b) and all(x.keys()==y.keys() and all(compare(x[k],y[k]) for k in x) for x,y in zip(a,b)),str(q))

def challenge():
    sk=v.Ed25519PrivateKey.generate()
    pk=sk.public_key()
    req=dict(execution='separate-test',stage=2)
    rec=v.sign(sk,dict(req,issued_ns=100,observed=None))
    for moment,want in [(99,'age'),(100,'valid'),(600_000_000_100,'valid'),(600_000_000_101,'age')]:
        v.require(v.gate(pk,rec,req,moment)==want,'boundary')
    v.require(v.gate(pk,rec,dict(req,stage=1),200)=='binding','stage')
    rec['body']['observed']='different'
    v.require(v.gate(pk,rec,req,200)=='signature','changed content')
    print('Extra controls passed for future, exact deadline, expiry, stage and modified body')

def main():
    os.chdir(Path(__file__).resolve().parent)
    paths=files()
    challenge()
    a,b,c=map(Path,('pack_1_scaling','pack_2_positions','pack_3_handoff'))
    model_sets=[]
    for base in (a,b,c):
        lock=v.load(base/'manifest.json')
        model_sets.append({r['id']:r for r in lock['models']})
    v.require(model_sets[0]==model_sets[1]==model_sets[2],'model identity')
    r1=v.verify1(a)
    r2=two.verify2(b)
    print('Pack 2 verified',len(r2),'first decisions')
    r3=three.verify3(c)
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        with contextlib.redirect_stdout(io.StringIO()):
            v.export(t/a,r1,[('R','S'),('P','S'),('R','P'),('C','S')])
            one.out=t/(a.name+'_analysis')
            one.stats(r1)
            two.report2(r2,t/(b.name+'_analysis'))
            v.export(t/c,r3,[('S','L'),('S','P'),('E','L'),('L','S')])
            three.summary(r3,t/(c.name+'_analysis'))
        tables=list(t.glob('*_analysis/*.csv'))
        v.require({p.relative_to(t).as_posix() for p in tables}=={p for p in paths if '_analysis/' in p and p.endswith('.csv')},'table inventory')
        for table in tables:check_table(table)
        print('Recomputed and matched',len(tables),'tables.')
    calls=sum(r['model_calls'] for r in r1+r3)+len(r2)
    print('Verified',len(r1+r2+r3),'trials and',calls,'logged calls. No model inference was repeated.')

if __name__=='__main__':main()
