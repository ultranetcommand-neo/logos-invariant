"""Test a necessary axial force sum for arbitrary coherent TT superpositions."""
from modes import *
def fields(par,N):
    p,_,_,_,_,_,w=sphere(N)
    # Use a real orthonormal beam basis before multiplying by plane-wave phases.
    A=[];jm=[]
    for j in [2,4,6]:
        for m in range(j+1):
            a=beam(j,m,par,N)[2].reshape(len(w),9)
            A.append(a.real*(np.sqrt(2) if m else 1))
            jm.append((j,m))
            if m:A.append(a.imag*np.sqrt(2));jm.append((j,-m))
    a=np.stack(A,axis=2)
    assert np.max(abs(np.einsum('qia,qib,q->ab',a,a,w,optimize=True)-np.eye(27)))<1e-11
    orders=np.arange(0,9,2) if par=='E' else np.arange(1,8,2)
    out=[]
    for l in orders:
        B=((2*l+1)*(-1)**(l//2)*eval_legendre(l,p@p.T)*w)@a.reshape(len(p),-1)
        out.append(B.reshape(len(p),9,27))
    # B modes share a global factor i that drops from products.
    F=np.stack(out,axis=2).reshape(len(p)*9,len(orders)*27)
    return orders,F,jm
def angular(par,N):
    p,_,_,_,_,_,w=sphere(N)
    orders,F,jm=fields(par,N)
    ans=np.zeros((2,7,2,6,len(orders),27,len(orders),27))
    for i,sites in enumerate([SITES[:12]/RP,SITES[12:]/RS]):
        v=sites@p.T
        for l in range(0,13,2):
            P=eval_legendre(l,v)
            Pd=np.polynomial.legendre.Legendre.basis(l).deriv()(v)
            for h,(a,b) in enumerate([(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]):
                radial=(sites[:,a]*sites[:,b])@P
                tang=((sites[:,a]@Pd)*p[:,b]+(sites[:,b]@Pd)*p[:,a])/2-(sites[:,a]*sites[:,b])@(v*Pd)
                for j,wt in enumerate([(l+1)*radial-tang,-l*radial-tang]):
                    mat=F.T@(np.repeat(w*wt,9)[:,None]*F)
                    ans[i,l//2,j,h]=mat.reshape(len(orders),27,len(orders),27)
    return orders,ans,jm
def evaluate(n,tensors,order):
    orders,tab,jm=tensors
    z,w=roots_legendre(order)
    k=L*np.sqrt(n*n-1)
    W=np.zeros((2,7,2,len(orders),len(orders)))
    for i,x in enumerate([RP,RS]):
        for j,(a,b) in enumerate([(0,x),(x,1)]):
            t=(z+1)*(b-a)/2+a
            f=spherical_jn(orders[None,:],k*t[:,None])
            for l in range(0,13,2):
                g=(t/x)**l/x if j==0 else (x/t)**l/t
                W[i,l//2,j]=f.T@((t*t*w*(b-a)/2*g)[:,None]*f)
    R=np.einsum('ijkab,ijkhaubv->ihuv',W,tab,optimize=True)*(n*L)**2/8
    M=np.array([np.block([[a,f,g],[f,b,h],[g,h,c]]) for a,b,c,f,g,h in R])
    assert np.max(abs(M-M.transpose(0,2,1)))<1.e-10
    return (M+M.transpose(0,2,1))/2
def blocks(R):
    a,b,c,f,g,h=R.reshape(-1,6,27,27).transpose(1,0,2,3)
    Z=np.concatenate([np.concatenate(t,axis=2) for t in ((a,f,g),(f,b,h),(g,h,c))],axis=1)
    return Z.reshape(*R.shape[:-3],81,81)
def sequence(tensors,limit,order):
    orders,tab,jm=tensors
    ns=np.arange(2,limit+1)
    knots=L*np.sqrt(ns**2-1)
    edges,ii=np.unique(np.array([RP*knots,RS*knots,knots]).ravel(),return_inverse=True)
    ix=ii.reshape(3,-1)
    half=np.diff(np.r_[0.,edges])/2
    t,w=roots_legendre(order)
    z=edges[:,None]+half[:,None]*(t-1)
    F=spherical_jn(orders[None,None,:],z[:,:,None])*z[:,:,None]
    R=np.zeros((len(ns),2,6,27,27))
    for l in range(0,13,2):
        for side,power in [(0,l),(1,-1-l)]:
            wt=half[:,None]*w*z**power
            if side:wt[0]=0 # first interval never enters outer part
            S=np.einsum('tqa,tqb,tq->tab',F,F,wt,optimize=True)
            if side:
                S=np.concatenate([np.cumsum(S[::-1],axis=0)[::-1][1:],np.zeros_like(S[:1])])
            else:S=np.cumsum(S,axis=0)
            for i in range(2):
                K=edges[ix[i]]
                coef=(S[ix[i]]-S[ix[2]] if side else S[ix[i]])*K[:,None,None]**(-1-power)
                W=tab[i,l//2,side].transpose(1,3,0,2,4)
                R[:,i]+=np.einsum('nab,abhij->nhij',coef,W,optimize=True)
    M=blocks(R)*(ns**2/(8*(ns**2-1)))[:,None,None,None]
    assert abs(M-M.transpose(0,1,3,2)).max()<1e-10
    return (M+M.transpose(0,1,3,2))/2
def tail(tensors,limit):
    # Analytic error estimate at n>limit. All integrals dimensionless.
    # Compare z*j_a times z*j_b with its averaged leading sinusoid product.
    from math import factorial
    orders,tab,jm=tensors
    Z=64.
    k=L*np.sqrt(limit**2-1)
    def coeff(a):
        a=int(a)
        return np.array([factorial(a+m)/(2**m*factorial(m)*factorial(a-m)) for m in range(a+1)])
    # Cauchy bound on integral from 0 to Z from the diagonal identity.
    # Direct evaluation here uses the known spherical Bessel functions at 64.
    j=spherical_jn(np.arange(10),Z)
    jm1=np.r_[np.cos(Z)/Z,j[:-1]]
    norm2=Z**3/2*(j[:9]**2-jm1[:9]*j[1:])
    assert max(norm2)<34
    rows=[]
    for i,x in enumerate((RP,RS)):
        K=x*k
        mat=np.zeros((81,81));bound=0.
        for l in range(0,13,2):
            for side in [0,1]:
                if l==0 and side:continue
                mean=1/(l+1) if not side else (1-x**l)/l
                for h,a in enumerate(orders):
                    for g,b in enumerate(orders):
                        d=np.convolve(coeff(a),coeff(b))
                        C=sum(d[r]*Z**(2-r) for r in range(2,len(d)))
                        B=blocks(tab[i,l//2,side,:,h,:,g,:])/8
                        B=(B+B.T)/2
                        norm=abs(np.linalg.eigvalsh(B)).max()
                        mean_sign=(-1.)**((int(a)-int(b))//2)/2
                        mat+=mean*mean_sign*B
                        # Leading cosine: monotone integration by parts.
                        # First correction d1 sin(2z)/(2z), then absolute C/z².
                        d1=d[1] if len(d)>1 else 0.
                        if side:
                            err=.5/K+d1/(2*K*K)+C/((l+2)*K*K)
                        else:
                            err=(34+Z/2)*(Z/K)**l/K+.5/K
                            err+=d1/(2*(Z if l==0 else K)*K)
                            err+=C/(Z*K) if l==0 else C/((l-1)*K*K)
                        bound+=norm*err
        assert np.max(abs(mat-mat.T))<1.e-10
        vals=np.linalg.eigvalsh(mat)
        rows.append([vals[0],vals[-1],bound,vals[0]-bound])
    return rows
if __name__=='__main__':
    rows=[];tails=[];peraxis={}
    for par in ('E','B'):
        T=angular(par,16)
        H=sequence(T,1000,32)
        check=sequence(angular(par,19),1000,40)
        diff=abs(H-check).max()
        assert diff<2e-10,diff
        print(par,'refinement max entry',diff)
        del check
        for n in [2,3,4,6,8,12,25]:
            ref=evaluate(n,T,max(160,10*n))
            assert abs(ref-H[n-2]).max()<1e-10
        for i,name in enumerate(['P','S']):
            vals=np.linalg.eigvalsh(H[:,i])
            lo=vals[:,0].argmin()
            print(par,name,'min eigenvalue and n',vals[lo,0],lo+2)
            assert vals.min()>.05
            for r,y in enumerate(vals):rows.append([par,name,r+2,y[0],y[-1]])
        tailrows=tail(T,1000)
        print(par,'tail',tailrows)
        assert min(r[-1] for r in tailrows)>.10
        tails.extend([[par,side,*r] for side,r in zip(('P','S'),tailrows)])
        peraxis[par+'_n2']=H[0];peraxis[par+'_n1000']=H[-1]
        # Unrelated direct force projection of the m=2 complex example for z.
        for j in (2,4,6):
            for m in range(j+1):
                idx=[b for b,t in enumerate(T[2]) if t[0]==j and abs(t[1])==m]
                acc=np.array([row[-3:] for row in all_sites(j,m,par,2)])
                for i,ids in enumerate([slice(None,12),slice(12,None)]):
                    val=-(acc[ids,2]@SITES[ids,2])
                    diag=H[0,i].diagonal()[54:][idx].mean()
                    assert abs(val-diag)<1.e-10,(val,diag)
        del H
    np.savez_compressed('axial_examples.npz',**peraxis)
    for name,cols,items in [('axial.csv','parity orbit n min_eigenvalue max_eigenvalue',rows),
                           ('tail.csv','parity orbit min_limit max_limit error_bound lower_bound',tails)]:
        with open(name,'w',newline='') as out:
            writer=csv.writer(out);writer.writerow(cols.split());writer.writerows(items)
