"""Finite search with the full angular point potential. Requires NumPy.
This is a double-precision grid sensitivity test, not an interval proof."""
import numpy as np
from itertools import product, permutations
import json
from pathlib import Path
import sys

def shell(t):
    return np.array(sorted({tuple(np.array(z)*i)
                    for z in permutations((np.sqrt(1-2*t),np.sqrt(t),np.sqrt(t)))
                    for i in product([-1,1],repeat=3)}))

def poly(l,x):
    c=np.zeros(l+1)
    c[-1]=1
    return np.polynomial.legendre.legval(x,c)

def scan():
    # 200 radii in primary units, excluding primary surface r=1
    R=np.sqrt(3)/2
    grid=np.arange(20,221)
    r=grid[grid!=100]/100
    assert len(r)==200
    ns=np.arange(1,500)/1000
    P=shell(.5)
    counts=[0]*6
    cases=[]
    for t in ns:
        x=np.sqrt(1-2*t)
        y=np.sqrt(t)
        Q=shell(t)
        # axis, diagonal, primary (two polarizations), secondary (two polarizations)
        N=np.array([[1,0,0],[1,1,1],[1.,1,0],[1.,1,0],[x,y,y],[x,y,y]])
        U=np.array([[0,1,0],[0,1,-1],[1,-1,0],[0,0,1],[-2*y,x,x],[0,1,-1.]])
        N/=np.linalg.norm(N,axis=1)[:,None]
        U/=np.linalg.norm(U,axis=1)[:,None]
        def derivatives(A):
            w=N@A.T
            d=U@A.T
            a=r[:,None,None]
            D=np.sum(A*A,axis=1)+a*a-2*a*w
            return -np.stack([(D**(-.5)).sum(axis=2),
                     (a*d*D**(-1.5)).sum(axis=2),
                     (3*a*a*d*d*D**(-2.5)-a*w*D**(-1.5)).sum(axis=2)])
        J=derivatives(P)
        L=derivatives(R*Q)
        # Fix m by meridional stationarity. A vanishing denominator is skipped.
        safe=abs(L[1,:,4])>1e-10
        m=np.divide(-J[1,:,4],L[1,:,4],where=safe,out=np.zeros_like(r))
        H=J+L*m[None,:,None]
        ok=safe & (m>0) & (m<1)
        counts[0]+=int(safe.sum())
        counts[1]+=int(ok.sum())
        ok&=(H[2,:,2:]>1e-9).all(axis=1)
        counts[2]+=int(ok.sum())
        ok&=(H[2,:,:2]<-1e-9).all(axis=1)
        counts[3]+=int(ok.sum())
        ok&=(H[0,:,4]>H[0,:,2]+1e-9)
        counts[4]+=int(ok.sum())
        norms=[]
        for degree in (4,6,12):
            def w(s):
                return (np.minimum(r,s)/np.maximum(r,s))**degree/np.maximum(r,s)
            W=w(1)
            B=w(R)*m
            sq=(W**2*poly(degree,P@P.T).sum()+2*W*B*poly(degree,P@Q.T).sum()+
                B**2*poly(degree,Q@Q.T).sum())/(2*degree+1)
            norms.append(np.sqrt(np.maximum(0,sq)))
        ok&=(norms[0]>norms[1]+1e-9)&(norms[1]>norms[2]+1e-9)&(norms[2]>1e-9)
        counts[5]+=int(ok.sum())
        for i in np.flatnonzero(ok):
            cases.append(dict(t=float(t),radius=float(r[i]),mass_ratio=float(m[i]),
                          hessian=H[2,i].tolist(),rms=[float(h[i]) for h in norms]))
    return dict(layouts=len(ns),radii=len(r),attempts=len(ns)*len(r),
                cumulative=dict(zip(['solvable','positive_lighter_secondary','positive_local_curvatures',
                'face_centers_maxima','primary_deeper','ordered_rms'],counts)),
                examples=cases[:5])
if __name__=='__main__':
    result=scan()
    if '--verify' in sys.argv:
        saved=json.loads(Path(__file__).with_name('scan.json').read_text())
        assert result['cumulative']==saved['cumulative']
        print('PASS  Full point potential grid counts.')
    else:print(json.dumps(result,indent=2))
