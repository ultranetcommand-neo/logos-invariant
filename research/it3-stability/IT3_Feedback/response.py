"""Check full, unexpanded radial response on the positive real axis.
Also evolve a site-only perturbation, with the full set of wall and Q modes at rest."""
from modes import *
from scipy.linalg import expm
from scipy.special import spherical_in
from feedback_bound import kernel
from scipy.optimize import bisect
def exact(solar,law):
    K,w,*_=condition(solar)
    J=gyro('100')
    ll,B0,d,add,W=maps(ALL)
    B,D,M=completion(ALL,w,law)
    nb=len(ll)
    # Remove the derivative approximation. Use the exact frequency-dependent derivative instead.
    bare=M.copy(); bare[:nb]-=delay**2*add
    def response(z):
        arg=np.sqrt(LAMBDA**2+delay**2*w*z*z)
        direct=ll+arg*spherical_in(ll+1,arg)/spherical_in(ll,arg)
        direct[0]=1.0
        E=D+np.diag(bare*w*z*z+np.r_[direct-d,np.zeros(5)])
        assert np.linalg.eigvalsh(E)[0]>0
        H=np.linalg.solve(E,B.T)
        return K+2*z*J+z*z*np.eye(108)-B@H/w,H
    # The sign brackets are deliberately wider than the uncertainty of the full eigenproblem.
    lo,hi=(1.285712,1.285717) if solar else (1.774,1.777)
    sign=lambda x:np.linalg.slogdet(response(x)[0])[0]
    left,right=sign(lo),sign(hi)
    assert left*right==-1
    z=bisect(sign,lo,hi,xtol=1e-13)
    T,H=response(z)
    U,dv,V=np.linalg.svd(T)
    v=V[-1];b=H@v
    assert dv[-1]<1e-10 and np.linalg.norm(b[-5:])>1e-10
    k,g=coupled(solar,'100',ALL,law)
    approx=eigvals(pencil(k,g)).real.max()
    assert abs(z-approx)<1e-8
    scale=np.max(np.linalg.norm((v/np.repeat(np.sqrt(m),3)).reshape(36,3),axis=1))
    return [solar,law,lo,hi,left,right,z,approx,dv[-1],np.linalg.norm(b[:nb])/scale,np.linalg.norm(b[-5:])/scale],v/scale
def evolve(solar,law,v):
    k,g=coupled(solar,'100',ALL,law)
    K,w,*_=condition(solar)
    B,D,M=completion(ALL,w,law)
    A=pencil(k,g);n=len(k);h=np.pi/128
    cold=np.zeros(2*n);cold[:108]=v
    # Exact linear propagator. Only the sites are displaced. All velocities and wall and Q amplitudes start at zero.
    step=expm(A*h)
    factor=np.repeat(np.sqrt(m),3)
    sample=[];y=cold.copy()
    for j in range(129):
        sites=y[:108]/factor
        wall=y[108:n]/np.sqrt(M)
        a=np.max(np.linalg.norm(sites.reshape(36,3),axis=1))
        sample.append([solar,law,j/256,a,np.linalg.norm(wall[1:-5]),np.linalg.norm(wall[-5:]),abs(wall[0])])
        if j<128:y=step@y
    # Alternative calculation with a single full step, and conservation of the quadratic energy.
    assert np.linalg.norm(y-expm(A*np.pi)@cold)/np.linalg.norm(y)<1e-7
    E=lambda v:v[:n]@k@v[:n]+v[n:]@v[n:]
    assert abs(E(y)-E(cold))/(y@y)<1e-7
    assert a>1 and sample[-1][4]>0 and sample[-1][5]>0
    print('Released at rest',solar,law,'half-turn site growth, wall and tensor norms, radial mode',*sample[-1][3:])
    return sample
def main():
    direct=[];seq=[]
    # Independent cross-check of the Gram matrix through l=8 including odd degrees.
    B=maps(ALL)[1];G=kernel(8);delta=G-B@B.T
    assert np.linalg.norm(delta-np.eye(108)*np.trace(delta)/108)<1e-10
    for solar in [0,1]:
        for law in ['pulse','slow_mixed']:
            row,v=exact(solar,law)
            print('Full frequency calculation',*row)
            direct.append(row)
            seq.extend(evolve(solar,law,v))
    write('exact_response.csv','fixed_sun law bracket_lo bracket_hi sign_lo sign_hi exact_root low_frequency_root sigma_min wall_norm tensor_norm',direct)
    write('evolution.csv','fixed_sun law turns max_site_motion wall_norm tensor_norm radial_magnitude',seq)
if __name__=='__main__':main()
