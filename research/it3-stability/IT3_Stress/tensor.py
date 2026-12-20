"""Direct quadratic curvature calculation in the chosen synchronous TT gauge.
Columns t_AB are -<G^[2]_AB> in dimensionless units. No topological
source or boundary reaction is silently assigned to them."""
from modes import *
eta=np.diag([-1.,1.,1.,1.])
E=np.einsum
def coeff(h,d,dd):
    # d[f,b,c]=partial_f h_bc, dd[g,f,b,c]=partial_g partial_f h_bc.
    a=E('ad,bdc->abc',eta,d)
    G=(a+a.transpose(0,2,1)-E('ad,dbc->abc',eta,d))/2
    b=E('ad,fbdc->fabc',eta,dd)
    dG=(b+b.transpose(0,1,3,2)-E('ad,fdbc->fabc',eta,dd))/2
    d2G=-E('ae,fek,kbc->fabc',eta,d,G)-E('ae,ek,fkbc->fabc',eta,h,dG)
    div=lambda X:E('aabc->bc',X)-E('caba->bc',X)
    R1=div(dG)
    R2=div(d2G)+E('aae,ebc->bc',G,G)-E('ace,eba->bc',G,G)
    s1=E('ab,ab',eta,R1)
    s2=E('ab,ab',eta,R2)-E('ab,ab',eta@h@eta,R1)
    G2=R2-.5*(eta*s2+h*s1)
    # Linearized Ricci for the massive dispersion, with coordinates ct/R.
    assert np.max(abs(R1+L**2*h/2))<2e-10
    assert abs(G2-G2.T).max()<1e-12
    return R2,G2
def jets(j,m,par,n,N):
    p,w,A=beam(j,m,par,N)
    k=L*np.sqrt(n*n-1)
    phase=np.exp(1j*k*SITES@p.T)*w
    wave=1j*np.column_stack([np.full(len(w),-n*L),k*p])
    D=np.concatenate([np.ones((len(w),1)),wave,(wave[:,:,None]*wave[:,None,:]).reshape(-1,16)],axis=1)
    v=phase@(D[:,:,None]*A.reshape(len(w),1,9)).reshape(len(w),-1)
    T=np.zeros((36,21,4,4),complex)
    T[:,:,1:,1:]=v.reshape(36,21,3,3)
    return T
def main():
    out=[];worst=0.;quad=0.;ang=0.
    for j in (2,4,6):
        for m in range(j+1):
            for par in ('E','B'):
                n=2
                a=jets(j,m,par,n,32)
                b=jets(j,m,par,n,40)
                quad=max(quad,np.max(abs(a-b)))
                for idx,J in enumerate(a):
                    h=J[0];d=J[1:5];dd=J[5:].reshape(4,4,4,4)
                    assert abs(np.trace(h))<1e-12
                    assert abs(E('aab->b',d)).max()<2e-12
                    # Bilinear real and imaginary products give exact time average.
                    R,G=.5*(np.array(coeff(h.real,d.real,dd.real))+np.array(coeff(h.imag,d.imag,dd.imag)))
                    expect=(n*L)**2/8*np.sum(abs(h)**2)
                    worst=max(worst,abs(R[0,0]+expect))
                    r=np.linalg.norm(SITES[idx]);u=SITES[idx,2]/r
                    vals=profile(j,m,par,n,[r])[0]
                    predicted=sum(v*eval_legendre(2*l,u) for l,v in enumerate(vals))
                    ang=max(ang,abs(predicted-np.sum(abs(h)**2)))
                    out.append([j,m,par,n,idx,*(-G[np.triu_indices(4)]),-R[0,0],expect])
    print('Time-averaged full curvature tensors',len(out))
    print('Peak direct quadrature discrepancy for jets',quad)
    print('Peak contracted intensity mismatch',ang)
    print('Peak R00 mean identity discrepancy',worst)
    assert quad<1e-9 and worst<1e-11 and ang<1e-12
    with open('stress.csv','w',newline='') as stream:
        a=csv.writer(stream)
        a.writerow(['j','m','parity','n','site_id']+['t%d%d'%(i,j) for i,j in zip(*np.triu_indices(4))]+['negative_R00','intensity_source'])
        a.writerows(out)
if __name__=='__main__':main()
