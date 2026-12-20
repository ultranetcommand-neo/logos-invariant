"""Full spectra of dynamical comparison models, plus a parity theorem check."""
from model import *
from scipy.linalg import eig, eigvals
from scipy.optimize import linear_sum_assignment
EVEN=(0,2,4,6,8)
ALL=tuple(range(9))
def write(name,header,data):
    with open(name,'w',newline='') as f:
        obj=csv.writer(f);obj.writerow(header.split());obj.writerows(data)
def cert(K,J):
    H=P.T@K@P;G=2*P.T@J@P
    C=H+np.eye(54)*2/3
    A=pencil(H,G)
    vals=eigvals(A)
    tr=lambda a:np.trace(a)
    T=tr(C@C);U=tr(C@C@C)
    mom=np.array([(-1)**j*tr(np.linalg.matrix_power(A,2*j))/2 for j in (1,2,3)])
    assert np.max(abs(mom-[36,T+120,U+4*T+272]))<1e-8
    gap=mom[1]**2-mom[0]*mom[2];x=np.sqrt(T/6)
    assert gap>=36*(128+x*x*((x-3)**2+7))
    assert sum(vals.real>1e-7)>0
    return vals,[T,U,*mom,gap,int(sum(vals.real>1e-7)),max(vals.real)]
def main():
    data=[];roots=[];iso=[];lookup={};direction=[]
    for solar in [0,1]:
        K,w,c4,c6,res=condition(solar)
        print('fixed Sun',solar,'c4,c6,w',c4,c6,w,'max equilibrium residual',res)
        for code in axes:
            J=gyro(code);ev,row=cert(K,J)
            print('  pair sector',code,'growing, max',row[-2:])
            iso.append([solar,code,*row])
            for fam,ell in [('even',EVEN),('all',ALL)]:
                for law in ('uncoupled_Q','pulse','slow_mixed'):
                    k,g=coupled(solar,code,ell,law)
                    mat=pencil(k,g)
                    z,V=eig(mat)
                    # Polynomial residual in acceleration units. Check the entire spectrum.
                    n=len(k);v=V[:n]/np.linalg.norm(V[:n],axis=0)
                    e=np.linalg.norm(k@v+(g@v+v*z)*z,axis=0)
                    rel=np.max(e/(np.linalg.norm(k,2)+2*abs(z)+abs(z)**2))
                    assert rel<1e-10
                    pairs=abs(z[:,None]+z[None,:])
                    i,j=linear_sum_assignment(pairs)
                    pair=max(pairs[i,j])
                    assert pair<1e-5
                    count=[int((z.real>1e-6).sum()),int((z.real< -1e-6).sum()),int((abs(z.real)<=1e-6).sum())]
                    assert count[0]==count[1] and count[0]>0
                    dist=abs(ev[:,None]-z[None,:])
                    i,j=linear_sum_assignment(dist)
                    match=max(dist[i,j])
                    if fam=='even':assert match<1e-5
                    fact=completion(ell,w,law)
                    B,D,M=fact
                    chi=np.linalg.eigvalsh(np.linalg.inv(D)[1:-5,1:-5])[-1]
                    assert chi<1.
                    row=[solar,code,fam,law,len(z),*count,max(z.real),rel,pair,match,chi]
                    data.append(row)
                    roots.extend([solar,code,fam,law,a.real,a.imag] for a in z)
                    lookup[solar,code,fam,law]=max(z.real)
    write('pair_sector.csv','fixed_sun axis T U S1 S2 S3 gap growing max_growth',iso)
    write('cases.csv','fixed_sun axis harmonics wall_model roots growing decaying neutral max_growth matrix_relative_residual opposite_pair_error pair_sector_distance compliance_norm',data)
    write('roots.csv','fixed_sun axis harmonics wall_model real_over_spin imag_over_spin',roots)
    print(len(data),'cases',len(roots),'roots, min/max growing',min(q[5] for q in data),max(q[5] for q in data))
    print('max residual',max(q[9] for q in data),'max even sector matching error',max(q[11] for q in data if q[2]=='even'))
    print('max response bound',max(q[-1] for q in data))
    for sun in [0,1]:
        for mode in ['even','all']:
            for kind in ['uncoupled_Q','pulse','slow_mixed']:
                row=next(t for t in data if t[:4]==[sun,'100',mode,kind])
                print(row[:9])
if __name__=='__main__':main()
