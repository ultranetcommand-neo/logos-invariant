"""Can even unrestricted angular coefficients produce the required tidal
force on all 36 sites? Linear subspace test. No coefficients are calibrated."""
from modes import *
from scipy.special import sph_harm_y
def harmonics(x,l):
    r=np.linalg.norm(x,axis=1)
    theta=np.arccos(x[:,2]/r);az=np.arctan2(x[:,1],x[:,0])
    st=np.sin(theta);ct=np.cos(theta);cp=np.cos(az);sp=np.sin(az)
    et=np.stack((ct*cp,ct*sp,-st),axis=1)
    ep=np.stack((-sp,cp,0*st),axis=1)
    cols=[];derivs=[]
    for m in range(l+1):
        y,d=sph_harm_y(l,m,theta,az,diff_n=1)
        g=d[:,0,None]*et+d[:,1,None]*ep/st[:,None]
        if m:
            cols.extend([y.real*np.sqrt(2),y.imag*np.sqrt(2)])
            derivs.extend([g.real*np.sqrt(2),g.imag*np.sqrt(2)])
        else:cols.append(y.real);derivs.append(g.real)
    return np.column_stack(cols),np.stack(derivs,axis=2)
@lru_cache(None)
def basis(l):
    y,g=harmonics(SITES,l)
    r=np.linalg.norm(SITES,axis=1)
    return y[:,None,:]*(SITES/r[:,None])[:,:,None],g/r[:,None,None]
def response_columns(par,n,l,order):
    # For a fixed j=2 and parity, each L in 0,2,4 occurs once
    # in the symmetric product. All orders of L share a radial factor.
    vals=[response(2,2,par,n,r,order=order) for r in (RP,RS)]
    f,df=[np.repeat([v[which][l//2] for v in vals],[12,24]) for which in (0,1)]
    radial,tangent=basis(l)
    return -(df[:,None,None]*radial+f[:,None,None]*tangent).reshape(108,-1)
def unit_column_span(A,eps=1e-10):
    A=A/np.linalg.norm(A,axis=0,keepdims=True)
    u,s,v=np.linalg.svd(A,full_matrices=False)
    return u[:,s>eps],s
def audit(ns,order):
    radial,tangent=basis(2);r=np.linalg.norm(SITES,axis=1)[:,None,None]
    target,_=unit_column_span((2*r*radial+r*r*tangent).reshape(108,-1))
    U=np.where(abs(SITES[12:])>.5,-1.,1.)*np.sign(SITES[12:])/np.sqrt(3)
    cols=np.zeros((36,3,3))
    cols[:12,:,0]=SITES[:12];cols[12:,:,1]=SITES[12:];cols[12:,:,2]=U
    columns=[cols.reshape(108,3)]
    for n in ns:
        for par in ['E','B']:
            for l in (2,4):columns.append(response_columns(par,n,l,order))
    A=np.column_stack(columns)
    Q,s=unit_column_span(A)
    full,_=unit_column_span(np.column_stack([A,target]))
    residual=target-Q@(Q.T@target)
    vals=np.linalg.svd(residual,compute_uv=False)
    return [Q.shape[1],full.shape[1],s[Q.shape[1]-1],*vals]
def main():
    rows=[]
    for ns in [(2,),(3,),(4,),(6,),(8,),(12,),(2,3),(2,3,4,6,8,12)]:
        values=audit(ns,160);again=audit(ns,220)
        print(ns,'ranks',values[:2],'smallest retained singular value',round(values[2],8),
              'residual singular values',np.round(values[3:],8))
        assert np.max(abs(np.array(values)-again))<1e-8
        rows.append(['+'.join(map(str,ns)),*values])
    with open('subspaces.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['n','rank_background_and_waves','rank_with_tide','min_retained_singular_value',
                    'residual_1','residual_2','residual_3','residual_4','residual_5'])
        w.writerows(rows)
if __name__=='__main__':main()
