"""Optional extension of feedback_bound.py to arbitrary wall gyroscopic terms."""
from feedback_bound import *
def bound(K,J,L,x):
    # Every point on the vertical line segment x+i[0,6] is bounded
    # by a midpoint resolvent and a matrix Neumann series.
    pending=[(0.,6.)]
    boxes=0; worst=0.
    while pending:
        lo,hi=pending.pop()
        h=(hi-lo)*.5
        z=x+1j*(lo+h)
        delta=h*(2*abs(z)+2+h)
        P=z*z*I+2*z*J+K
        U=np.linalg.inv(P)
        assert np.linalg.norm(P@U-I,'fro')<1e-10
        d=delta*np.linalg.norm(U,2)
        if d<.5:
            b=np.linalg.norm(L.T@U@L,2)+delta*np.linalg.norm(L.T@U,2)*np.linalg.norm(U@L,2)/(1-d)
            worst=max(worst,b*np.hypot(x,hi)/x)
            boxes+=1
        else:
            assert h>1e-5
            pending.extend([(lo,lo+h),(lo+h,hi)])
    # For |Im z| >= 6 the remaining norm bound decreases with |z|.
    t=np.hypot(x,6.)
    assert t*t-2*t-np.linalg.norm(K,2)>0
    tail=(t/x)*np.linalg.norm(L,2)**2/(t*t-2*t-np.linalg.norm(K,2))
    return max(worst,tail),boxes
if __name__=='__main__':
 G=kernel(64)
 basis={'100':[1,0,0],'110':[1,1,0],'111':[1,1,1],'123':[1,2,3]}
 cuts={'gravity':[1.57,1.97,1.81,1.89],'solar_gravity':[1.17,1.25,1.33,1.33]}
 with open('balance.csv') as fp:
    data=list(csv.DictReader(fp))
 for case,xx in cuts.items():
    item=next(z for z in data if z['case']==case)
    c4,c6,w=(float(item[a]) for a in ['c4','c6','omega_squared'])
    K=(p[case+'_K']+c4*H(4)+c6*H(6))/w-2*I/3
    L=np.linalg.cholesky(G/w)
    for (name,u),x in zip(basis.items(),xx):
        u=u/np.linalg.norm(u)
        J=np.kron(np.eye(36),np.cross(u,np.eye(3)).T)
        A=np.block([[0*I,I],[-K,-2*J]])
        eig=np.linalg.eigvals(A)
        count=np.sum(eig.real>x)
        assert count and min(abs(eig.real-x))>.005
        b,n=bound(K,J,L,x)
        print(case,name,'Re>',x,'count',count,'boxes',n,'transfer bound',b,'reciprocal',1/b,flush=True)
        assert b<1
