"""Force balance as a necessary condition, then an independent 216-root test.
No measured orbit or desired eigenfrequency enters the calculation."""
from shell import np, X, U, prev, csv, r, grav
from scipy.linalg import block_diag, eig
from scipy.optimize import linear_sum_assignment
from scales import SOLAR
I=np.eye(3)
def poly(l,x):
    # Cartesian polynomial evaluation with exact integer coefficients.
    a=np.sum(x*x,axis=1);b=np.sum(x**4,axis=1)
    if l==4:return (35*b-21*a**2)/8
    if l==6:return (231*np.sum(x**6,axis=1)-315*a*b+90*a**3)/16
    raise ValueError(l)
def grad(l,x):
    a=np.sum(x*x,axis=1,keepdims=True);b=np.sum(x**4,axis=1,keepdims=True)
    if l==4:return (140*x**3-84*a*x)/8
    if l==6:return (1386*x**5-315*(2*x*b+4*a*x**3)+540*a*a*x)/16
def H(l):
    t=np.stack([grad(l,X+1j*1e-20*v).imag/1e-20 for v in I],axis=2)
    assert np.max(abs(t-t.transpose(0,2,1)))<1e-10
    assert np.max(abs(t.trace(axis1=1,axis2=2)))<1e-10
    assert np.max(abs(np.sum(X*grad(l,X),axis=1)-l*poly(l,X)))<1e-12
    return block_diag(*t)
def pos_eig(A,tol=1.e-7):
    z,T=eig(A)
    err=np.linalg.norm(A@T-T*z,axis=0).max()/np.linalg.norm(A,2)
    i,j=linear_sum_assignment(abs(z[:,None]+z[None,:]))
    assert max(abs(z[i]+z[j]))<1.e-6 and err<1.e-10
    assert len(z)==216
    counts=[int((z.real>tol).sum()),int((z.real< -tol).sum()),int((abs(z.real)<=tol).sum())]
    assert counts[0]==counts[1] and counts[0]>0
    return z,err,counts
def main():
    collect=[];roots=[];accels=[]
    for case,sun,k in [('gravity',0,0),('solar_gravity',SOLAR,0),('previous',0,1),
            ('solar_links',SOLAR,1),('responsive',0,0),('solar_responsive',SOLAR,0)]:
        a=prev[case+'_acc']
        if case in ['gravity','solar_gravity']:
            expect=grav(np.r_[np.ones(12),np.ones(24)*.1])-sun*X/r[:,None]**3
            assert np.max(abs(expect-a))<1.e-10
        M=np.stack([-grad(4,X),-grad(6,X),2*X/3],axis=2).reshape(108,3)
        # Three independent components. No least-squares selection of amplitudes.
        ix=[0,36,37]
        assert np.linalg.matrix_rank(M[ix])==3
        c4,c6,w=np.linalg.solve(M[ix],-a.reshape(-1)[ix])
        K=prev[case+'_K']+c4*H(4)+c6*H(6)
        assert w>0
        store=[]
        for code,axis in [('100',[1,0,0]),('110',[1,1,0]),('111',[1,1,1]),('123',[1,2,3])]:
            u=axis/np.linalg.norm(axis)
            spin=w*(X-(X@u)[:,None]*u)
            tide=w*((X@u)[:,None]*u-X/3)
            balance=a-c4*grad(4,X)-c6*grad(6,X)+tide+spin
            res=np.linalg.norm(balance,axis=1).max()
            assert res<1e-9
            for i,z in enumerate(balance):accels.append([case,code,i,*z])
            J=np.kron(np.eye(36),np.cross(u,np.eye(3)).T)
            J0=np.eye(108)
            C=K/w;E=C-2*J0/3
            A=np.block([[np.zeros_like(E),J0],[-E,-2*J]])
            # Compare Hessian formulation to the full physical rotating linearization.
            Aphys=C-np.kron(np.eye(36),np.outer(u,u)-I/3)+J@J
            assert np.max(abs(E-Aphys))<1.e-12
            z,err,counts=pos_eig(A)
            B=A@A
            moments=np.array([-np.trace(B),np.trace(B@B),-np.trace(B@B@B)])/2
            assert np.max(abs(moments-[((1j*z)**(2*i)).sum()/2 for i in [1,2,3]]))<1.e-7
            S1,S2,S3=moments
            if case in ('gravity','solar_gravity'):
                t=np.trace(C@C);v=np.trace(C@C@C)
                expected=[72,t+240,v+4*t+544]
                assert max(abs(moments-expected))<1.e-8
                assert S2*S2>S1*S3
            for val in z:roots.append([case,code,val.real,val.imag])
            collect.append([case,code,c4,c6,w,res,err,*counts,z.real.max(),*moments,S2*S2-S1*S3])
            store.append(counts[0])
        print(case,'c4, c6, w',*[round(q,10) for q in (c4,c6,w)],'positive counts',store)
    for fn,head,rows in [('balance.csv','case axis c4 c6 omega_squared max_acceleration eigen_residual positive negative imaginary max_real S1 S2 S3 moment_violation',collect),
              ('spectrum.csv','case axis real_over_omega imaginary_over_omega',roots),
              ('equilibrium.csv','case axis id rx ry rz',accels)]:
        with open(fn,'w',newline='') as f:
            w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
if __name__=='__main__':main()
