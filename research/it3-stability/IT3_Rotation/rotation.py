"""All 216 frozen positional roots in the co-rotating frame, including
adiabatic relaxation in all 168 independent real field directions.
These are local Jacobians at a forced departure, not Floquet exponents.
"""
from layer import X0 as X, shell, np, csv, json, Path
from scales import CLOCK, TIME, OMEGA, SOLAR, RMID, C, YEAR
from scipy.linalg import eig,eigvalsh,eigvals,block_diag,null_space
from scipy.optimize import linear_sum_assignment
if not __debug__:raise RuntimeError('Enable assertions')
eye=np.eye(3)
def unit(d):return np.array(d,float)/np.linalg.norm(d)
def tilt(axis):
    u=unit(axis);a,b,c=u
    J=np.array([[0,-c,b],[c,0,-a],[-b,a,0.]])
    h=unit(np.cross(u,eye[np.argmin(abs(u))]))
    r=(h+1j*(J@h))/np.sqrt(2)
    V=np.column_stack([u,r,r.conj()])
    assert np.max(abs(J@V-V*np.array([0,-1j,1j])))<1e-14
    return u,J,V
def mechanics(mu,k,solar,layer):
    m=np.r_[np.ones(12),mu*np.ones(24)]
    H=np.zeros((108,108));f=np.zeros_like(X)
    def tidal(y):
        d=np.linalg.norm(y)
        return (eye-3*np.outer(y,y)/d**2)/d**3
    for i,x in enumerate(X):
        p=slice(3*i,3*i+3)
        H[p,p]+=solar*m[i]*tidal(x)
        f[i]-=solar*m[i]*x/np.linalg.norm(x)**3
        for j in range(i):
            q=slice(3*j,3*j+3)
            y=x-X[j]
            d=np.linalg.norm(y)
            b=k if j<12<=i and d<.51 else 0
            h=m[i]*m[j]*tidal(y)+b*eye
            H[p,p]+=h;H[q,q]+=h;H[p,q]-=h;H[q,p]-=h
            g=-(m[i]*m[j]/d**3+b)*y
            f[i]+=g;f[j]-=g
    if layer is not None:
        f+=m[:,None]*layer[0];H+=layer[1]
    A=f/m[:,None]
    mass=np.repeat(np.sqrt(m),3)
    K=H/(mass[:,None]*mass[None,:])
    assert np.max(abs(K-K.T))<1e-10
    # Check three infinitesimal rotations of the whole physical Hessian.
    for axis in eye:
        dx=np.cross(axis,X)
        assert np.max(abs(H@dx.ravel()+np.cross(axis,f).ravel()))<2e-9
    return m,K,A
def matching(a,b):
    dist=abs(a[:,None]-b[None,:])
    i,j=linear_sum_assignment(dist)
    return float(dist[i,j].max())
def signs(val,eps=1.e-7):
    a=val.real
    return [int(np.sum(a>eps)),int(np.sum(a< -eps)),int(np.sum(abs(a)<=eps))]
def spectrum(K,m,axis,free):
    # Deflate the gravity-only COM analytically before computing eigenvalues.
    u,j,V=tilt(axis)
    basis=np.eye(36) if not free else null_space(np.sqrt(m)[None,:])
    N=basis.shape[1];d=3*N
    B=np.kron(basis,eye)
    if free:assert abs(K@np.kron(np.sqrt(m)[:,None],eye)).max()<1e-11
    kr=B.T@K@B
    scale=np.sqrt(abs(eigvalsh(kr)).max())
    J=np.kron(np.eye(N),j)
    # Scaled canonical momentum p=(qdot+Omega J q)/scale.
    A0=np.block([[np.zeros_like(kr),scale*np.eye(d)],[-kr/scale,np.zeros_like(kr)]])
    A=A0-OMEGA*block_diag(J,J)
    U=np.hstack([np.kron(np.eye(N),v[:,None]) for v in V.T])
    Z=block_diag(U,U)
    centers=np.tile(np.repeat([0,1,-1],N),2)
    base=Z.conj().T@A0@Z
    assert abs(Z.conj().T@Z-np.eye(2*d)).max()<1.e-13
    # The graph of each invariant subspace has off-cluster coordinates T
    # times the in-cluster coordinates. Gap splitting avoids subtracting
    # two large frequencies to extract a small offset.
    mm=[];dd=[];res=[];min_proj=[];max_corr=[]
    normK=scale**2
    gap=(OMEGA-scale)**2-normK
    for nu in (0,1,-1):
        q=np.where(centers==nu)[0];r=np.where(centers!=nu)[0]
        aa=base[np.ix_(q,q)];bb=base[np.ix_(q,r)]
        cc=base[np.ix_(r,q)];ff=base[np.ix_(r,r)]
        gaps=1j*OMEGA*(centers[r,None]-nu)
        T=np.zeros_like(cc)
        for _ in range(8):
            T=-(cc+ff@T-T@(aa+bb@T))/gaps
        h=aa+bb@T
        T0=cc+ff@T+gaps*T-T@h
        assert abs(T0).max()<1e-9
        roots,vec=eig(h)
        y=np.empty((2*d,len(roots)),complex)
        y[q]=vec;y[r]=T@vec
        err=np.linalg.norm(base@y+1j*OMEGA*(centers[:,None]-nu)*y-y*roots,axis=0)/scale
        assert err.max()<5.e-11
        # Independently compare squared offsets with the projected stiffness.
        qq=q[:N]
        proj=eigvalsh(U[:,qq].conj().T@kr@U[:,qq])
        min_proj.append(min(abs(proj)))
        max_corr.append(abs(-roots[:,None]**2-proj).min(axis=1).max())
        assert min_proj[-1]>normK**2/gap
        # Include rounding when testing the exact-arithmetic estimate.
        assert max_corr[-1]<normK**2/gap+5.e-12*normK
        assert signs(roots)==[int(sum(proj<0)),int(sum(proj<0)),int(2*sum(proj>0))]
        res.extend(err);dd.extend(roots);mm.extend([nu]*len(roots))
    # Independent conventional Hamiltonian solve. This test never forms Omega^2.
    raw=eigvals(A)
    check=matching(raw,np.array(dd)+1j*OMEGA*np.array(mm))
    assert check<2.e-4,check
    if free:
        for nu in (0,1,-1):
            dd.extend([0j,0j]);mm.extend([nu,nu]);res.extend([0,0])
    assert len(dd)==216
    labels=np.array(mm);delta=np.array(dd)
    full=delta+1j*labels*OMEGA
    assert matching(full,-full)<1.e-6 and matching(full,full.conj())<1.e-6
    info=dict(roots=len(dd),pos_neg_imaginary=signs(delta),max_real=delta.real.max(),
              max_relative_residual=max(res),full_matrix_match=check,
              max_projected_squared_shift_error=max(max_corr),min_abs_projected_stiffness=min(min_proj),
              exact_arithmetic_projected_bound=normK**2/gap,velocity_scale=scale,
              COM_analytic_roots=6 if free else 0)
    return labels,delta,np.array(res),info
def main():
    layer=shell()
    refined=shell(nq=31,verify=False)
    diff=np.max(abs(refined[1]-layer[1]))
    assert diff<1.e-10
    report={'settings':dict(omega=OMEGA,solar_mass_ratio=SOLAR,time_years=TIME/YEAR),
            'field':layer[2],'quadrature_check':diff,'cases':{}}
    matrices=dict(field=layer[3],mixed=layer[4],relaxation=layer[5],x=X)
    lines=[];loc=[]
    specs=[('gravity',0,0,False),('responsive',0,0,True),('previous',1,0,True),
           ('solar_gravity',0,SOLAR,False),('solar_responsive',0,SOLAR,True),('solar_links',1,SOLAR,True)]
    for case,k,s,with_layer in specs:
        m,K,acc=mechanics(.1,k,s,layer if with_layer else None)
        matrices[case+'_K']=K;matrices[case+'_acc']=acc
        if case=='previous':
            assert abs(acc[0]@X[0]+6.727339990615183)<1e-11
        for v in ('001','110','111'):
            u,J,V=tilt([int(j) for j in v])
            perp=X-(X@u)[:,None]*u
            residual=acc+OMEGA**2*perp
            speed=OMEGA/TIME*RMID*np.linalg.norm(perp,axis=1)/C
            ratios=np.linalg.norm(residual,axis=1)/OMEGA**2
            a=-np.sum(acc[:12]*X[:12])/12
            rms=np.sqrt(np.mean(ratios[:12]**2))
            assert abs(rms**2-((a/OMEGA**2-2/3)**2+2/9))<1e-13
            tag=case+'_'+v
            c,d,e,out=spectrum(K,m,u,not s and not with_layer)
            out.update(primary_rms_scaled=rms,min_force_residual_in_model_units=np.linalg.norm(residual,axis=1).min(),
                       number_passing_1e_minus_9=int(np.sum(np.linalg.norm(residual,axis=1)<1.e-9)),
                       k=k,sun=s,layer=with_layer,superluminal_at_clock=int(np.sum(speed>1)))
            report['cases'][tag]=out
            print(tag,out['pos_neg_imaginary'],round(out['max_real'],7),out['number_passing_1e_minus_9'],flush=True)
            for i in np.lexsort((d.imag,d.real,c)):
                lines.append([case,v,c[i],d[i].real,d[i].imag,OMEGA*c[i]+d[i].imag,e[i]])
            for i in range(36):loc.append([case,v,i,speed[i],*acc[i],*residual[i],ratios[i]])
    with open('spectrum.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['case','axis','center_in_Omega','real','imag_offset','imag_total','relative_residual'])
        w.writerows(lines)
    with open('sites.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['case','axis','id','formal_speed_over_c','ax','ay','az','rx','ry','rz','R_norm_over_Omega_squared'])
        w.writerows(loc)
    np.savez_compressed('matrices.npz',**matrices)
    Path('summary.json').write_text(json.dumps(report,indent=2,default=float)+'\n')
if __name__=='__main__':main()
