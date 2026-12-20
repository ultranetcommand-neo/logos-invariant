"""Offline bundle check. No third-party imports. Use --replay-feedback for a fresh calculation."""
from collections import defaultdict
import csv
from hashlib import sha256
from pathlib import Path
import math
import shutil
import subprocess
import sys
import tempfile
import argparse
ROOT=Path(__file__).resolve().parent
STUDIES='Verification Response Coupled Rotation Stress Membrane Feedback'.split()

def require(test,message):
    if not test:
        raise SystemExit('FAIL '+message)

def verify_files():
    n=0
    for d in [ROOT]+[ROOT/('IT3_'+name) for name in STUDIES]:
        hashes=(d/'SHA256SUMS').read_text(encoding='utf8').splitlines()
        require(hashes,str(d))
        for row in hashes:
            digest,filename=row.split('  ',1)
            path=(d/filename).resolve()
            require(path.is_relative_to(d) and sha256(path.read_bytes()).hexdigest()==digest,filename)
            n+=1
    for a,b in [('Rotation/matrices.npz','Membrane/prior_matrices.npz'),
                ('Rotation/sites.csv','Membrane/prior_sites.csv'),
                ('Rotation/sites.csv','Stress/prior_sites.csv'),
                ('Membrane/prior_matrices.npz','Feedback/prior_matrices.npz'),
                ('Membrane/balance.csv','Feedback/balance.csv')]:
        require((ROOT/('IT3_'+a)).read_bytes()==(ROOT/('IT3_'+b)).read_bytes(),a+' -> '+b)
    print('PASS 7 studies,',n,'hash entries and 5 shared inputs')

def read_csv(path):
    with path.open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))

def spectra(folder,dynamic):
    keys=['fixed_sun','axis','harmonics','wall_model'] if dynamic else ['case','axis']
    key=lambda row:tuple(row[k] for k in keys)
    sub=read_csv(folder/('cases.csv' if dynamic else 'balance.csv'))
    data=read_csv(folder/('roots.csv' if dynamic else 'spectrum.csv'))
    groups=defaultdict(list)
    for row in data:
        x,y=[float(row[k]) for k in (('real_over_spin','imag_over_spin') if dynamic else ('real_over_omega','imaginary_over_omega'))]
        require(math.isfinite(x) and math.isfinite(y),'nonfinite spectrum')
        groups[key(row)].append(x)
    require(len(groups)==len(sub)==(48 if dynamic else 24) and set(groups)==set(map(key,sub)),'case keys')
    tol=1e-6 if dynamic else 1e-7
    positive=[]
    for row in sub:
        q=groups[key(row)]
        wanted=(316 if row['harmonics']=='even' else 388) if dynamic else 216
        require(len(q)==wanted,'dimension')
        u,v=sum(t>tol for t in q),sum(t< -tol for t in q)
        fields=('growing','decaying','neutral') if dynamic else ('positive','negative','imaginary')
        require((u,v,len(q)-u-v)==tuple(int(row[k]) for k in fields) and u==v and u>0,'growth counts')
        require(math.isclose(max(q),float(row['max_growth' if dynamic else 'max_real']),rel_tol=1e-9),'max growth')
        positive.append(u)
    require(len(data)==(16896 if dynamic else 5184),'root total')
    if dynamic:
        require(min(positive)==47 and max(positive)==60,'range of growing roots')
        pairs=read_csv(folder/'pair_sector.csv')
        require(len(pairs)==8 and all(float(p['gap'])>=4608 and int(p['growing'])>0 for p in pairs),'paired projection')
        exact=read_csv(folder/'exact_response.csv')
        require(len(exact)==4 and all(0<float(t['bracket_lo'])<float(t['exact_root'])<float(t['bracket_hi']) and
            float(t['sign_lo'])*float(t['sign_hi'])<0 and abs(float(t['exact_root'])-float(t['low_frequency_root']))<1e-8 for t in exact),'radial roots')
    print('PASS',folder.name,len(groups),'cases',len(data),'roots, growing range',min(positive),max(positive))

def run():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--replay-feedback',action='store_true')
    opts=args.parse_args()
    verify_files()
    spectra(ROOT/'IT3_Membrane',False)
    spectra(ROOT/'IT3_Feedback',True)
    if opts.replay_feedback:
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)/'IT3_Feedback'
            d.mkdir()
            for p in (ROOT/'IT3_Feedback').iterdir():
                if p.suffix=='.py' or p.name in {'balance.csv','prior_matrices.npz'}:shutil.copy2(p,d)
            subprocess.run([sys.executable,'-B','run.py'],cwd=d,check=True)
            spectra(d,True)
            def key(t):return tuple(t[k] for k in ['fixed_sun','axis','harmonics','wall_model'])
            old={key(t):t for t in read_csv(ROOT/'IT3_Feedback'/'cases.csv')}
            for t in read_csv(d/'cases.csv'):
                ref=old[key(t)]
                require(t['growing']==ref['growing'] and math.isclose(float(t['max_growth']),float(ref['max_growth']),rel_tol=1e-6),'replay comparison')
            print('PASS replayed feedback case counts and maximum rates')
if __name__=='__main__':run()
