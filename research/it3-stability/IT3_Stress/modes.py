"""Conditional TT response test. We KEEP the IT3 dispersion and temporal
clock and RELAX the wall for these controls. No eigenmode status is assumed."""
import os
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[name]='1'
from scales import LAMBDA as L
import numpy as np
from scipy.special import spherical_jn,eval_legendre,lpmv,roots_legendre
from itertools import product,permutations
from functools import lru_cache
import csv
if not __debug__: raise RuntimeError('Assertions required')
RP=np.sqrt(2/3);RS=np.sqrt(.5)
def orbit(t):
    return np.array(sorted({tuple(a*b for a,b in zip(p,w)) for p in permutations(t)
                     for w in product((1,-1),repeat=3)},reverse=True),float)/np.sqrt(12)
SITES=np.vstack([orbit((2,2,0)),orbit((2,1,1))])
assert np.allclose(np.linalg.norm(SITES,axis=1),np.r_[np.full(12,RP),np.full(24,RS)])
def sphere(N):
    z,w=roots_legendre(N)
    f=np.arange(2*N)*np.pi/N
    z=np.repeat(z,2*N);f=np.tile(f,N);w=np.repeat(w/(4*N),2*N)
    s=np.sqrt(1-z*z)
    p=np.column_stack((s*np.cos(f),s*np.sin(f),z))
    t=np.column_stack((z*np.cos(f),z*np.sin(f),-s))
    b=np.column_stack((-np.sin(f),np.cos(f),0*f))
    return p,t,b,z,s,f,w
@lru_cache(None)
def beam(j,m,par,N):
    # Project the trace-free angular Hessian of Y_jm onto the wave-vector
    # tangent basis (electric parity), then rotate one index for magnetic.
    p,t,b,z,s,f,w=sphere(N)
    y=lpmv(m,j,z)*np.exp(1j*m*f)
    yp=lpmv(m,j-1,z)*np.exp(1j*m*f) if m<j else 0.
    dy=(j*z*y-(j+m)*yp)/s
    plus= -.5*j*(j+1)*y - z*dy/s + m*m*y/s**2
    cross=1j*m*(dy-z*y/s)/s
    if par=='B':plus,cross=-cross,plus
    outer=lambda a,b: a[:,:,None]*b[:,None,:]
    A=plus[:,None,None]*(outer(t,t)-outer(b,b))+cross[:,None,None]*(outer(t,b)+outer(b,t))
    A/=np.sqrt(w@np.sum(abs(A)**2,axis=(1,2)))
    assert abs(np.trace(A,axis1=1,axis2=2)).max()<1.e-12
    assert abs(np.einsum('ijk,ik->ij',A,p)).max()<1.e-12
    return p,w,A
@lru_cache(None)
def intensity_basis(j,m,par,N=14):
    # The plane-wave expansion terminates at orbital j+2. Associated
    # modes have definite azimuth, so contracted intensity is zonal.
    p,w,A=beam(j,m,par,N)
    z,v=roots_legendre(N+1)
    obs=np.column_stack([np.sqrt(1-z*z),0*z,z])
    terms=[]
    for l in range(j+3):
        mat=((2*l+1)*(1j**l)*eval_legendre(l,obs@p.T)*w)@A.reshape(len(p),9)
        if l not in ([j-2,j,j+2] if par=='E' else [j-1,j+1]):
            assert abs(mat).max()<2e-12
        terms.append(mat)
    angular=np.stack(terms,axis=1)
    prod=np.einsum('rla,rka->rlk',angular,angular.conj()).real
    coeff=np.stack([np.einsum('r,rlk->lk',(2*h+1)*v*.5*eval_legendre(h,z),prod)
                    for h in range(2*j+5)])
    assert abs(coeff[2*j+1:]).max()<5e-11
    assert abs(coeff[1::2]).max()<5e-11
    return coeff[:2*j+1:2],angular,z
def profile(j,m,par,n,x,N=14):
    coeff=intensity_basis(j,m,par,N)[0]
    k=L*np.sqrt(n*n-1)
    vals=spherical_jn(np.arange(j+3)[None,:],k*np.atleast_1d(x)[:,None])
    return np.einsum('ri,hij,rj->rh',vals,coeff,vals)
def response(j,m,par,n,x,order=160,N=14):
    # Laplacian(phi) = (n Lambda)^2 |H|^2/8. Particular interior
    # potential with decaying exterior continuation and no wall term.
    v,w=roots_legendre(order)
    deg=np.arange(0,2*j+1,2)
    def integrate(a,b,powers):
        r=a+(b-a)*(v+1)/2
        return (w*(b-a)/2)@(r[:,None]**powers*profile(j,m,par,n,r,N))
    I=integrate(0,x,deg+2)*x**(-deg-1.)
    O=integrate(x,1,1-deg)*x**deg
    f=-(n*L)**2/(8*(2*deg+1))
    return f*(I+O),f*(-(deg+1)*I+deg*O)/x
def data(j,m,par,n,order=160,N=14):
    numbers=[]
    for x in [RP,RS]:
        phi,dphi=response(j,m,par,n,x,order,N)
        # Target Phi_2/c² = -(omega_spin R/c)^2 x²/3
        A=-3*phi[1]/x**2
        B=-3*dphi[1]/(2*x)
        numbers.extend([A,B,phi[2]])
    return np.array(numbers)
def all_sites(j,m,par,n):
    rows=[]
    axis=np.array([0.,0.,1.])
    for indices,x in [(range(12),RP),(range(12,36),RS)]:
        phi,dphi=response(j,m,par,n,x)
        for idx in indices:
            direction=SITES[idx]/x
            c=direction[2]
            a=np.zeros(3)
            for h,(f,g) in enumerate(zip(phi,dphi)):
                l=2*h
                PL=eval_legendre(l,c)
                dPL=l*(eval_legendre(l-1,c)-c*PL)/(1-c*c) if l else 0
                a-=g*PL*direction+(f/x)*dPL*(axis-c*direction)
            rows.append([j,m,par,n,idx,*a])
    return rows
def main():
    cases=[];records=[];forces=[];field=[]
    err=0
    for j in [2,4,6]:
        for m in range(j+1):
            for par in ('E','B'):
                for n in [2,3,4,6,8,12]:
                    A=data(j,m,par,n)
                    check=data(j,m,par,n,220,18)
                    err=max(err,np.max(abs(A-check)))
                    cases.append([j,m,par,n,*A])
                    if n==2:
                        forces.extend(all_sites(j,m,par,n))
    assert len(cases)==180 and err<1e-9
    print('Max absolute multipole change, refined radial and angular quadrature',err)
    for j,m,par,n,*vals in cases:
        if j==2 and n==2: print(j,m,par,n,np.array(vals))
    for par in ['E','B']:
        for r in np.linspace(.05,1,191):
            phi,dphi=response(2,2,par,2,r)
            field.append([par,r,-3*phi[1]/r**2,-3*dphi[1]/(2*r),phi[2]])
    for file,cols,rows in [('multipoles.csv','j m parity n AP BP Phi4P AS BS Phi4S',cases),
            ('profiles.csv','parity x A B Phi4',field),
            ('accelerations.csv','j m parity n site_id ax ay az',forces)]:
        with open(file,'w',newline='') as out:
            writer=csv.writer(out);writer.writerow(cols.split());writer.writerows(rows)
    print(len(cases),'bulk mode cases,',len(forces),'n=2 site evaluations.')
if __name__=='__main__':main()
