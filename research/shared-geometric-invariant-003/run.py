"""SGI-003: frozen passive capacitive bus circuit, no parameter estimation."""
import csv, hashlib, json, math, platform
from pathlib import Path
import numpy as np
import scipy
from scipy.linalg import eigh
from scipy.integrate import solve_ivp

ROOT=Path(__file__).resolve().parent
N=13
L0=1e-6
C0=1e-9
CC=1e-9
CB=1e-9
TIME=np.sqrt(L0*C0)
ISCALE=np.sqrt(C0/L0)
P=np.ones((N,N))/N
I=np.eye(N)
B=np.vstack([I,np.zeros((1,N))])
OFF=~np.eye(N,dtype=bool)
C_D=C0+CC
C_B=C0+CC*CB/(CB+N*CC)
WD=1/np.sqrt(L0*C_D)
WB=1/np.sqrt(L0*C_B)
DELTA=WB-WD
PEAK=np.pi/DELTA
TS=np.linspace(0,4*PEAK,1001)
Y0=I[:,0]

def full_cap(c0,cc,cb,pair=None):
    """Explicit physical capacitor stamping, including bus as real node."""
    c=np.zeros((N+1,N+1))
    for i in range(N):
        c[i,i]+=c0[i]
        c[i,i]+=cc[i]; c[N,N]+=cc[i]
        c[i,N]-=cc[i]; c[N,i]-=cc[i]
    c[N,N]+=cb
    if pair is not None:
        i,j,v=pair
        c[i,i]+=v; c[j,j]+=v; c[i,j]-=v; c[j,i]-=v
    return c

def effective(c0,cc,cb,pair=None):
    c=np.diag(c0+cc)-np.outer(cc,cc)/(cb+np.sum(cc))
    if pair is not None:
        i,j,v=pair; vec=I[:,i]-I[:,j]; c+=v*np.outer(vec,vec)
    return c

def nominal():
    return np.full(N,L0),np.full(N,C0),np.full(N,CC),CB

def mode_generator(l,c):
    """Symmetric dimensionless coordinate q=C^(1/2)V; transform to voltages."""
    e,v=eigh(c/C0)
    sq=(v*np.sqrt(e))@v.T
    inv=(v/np.sqrt(e))@v.T
    a=inv@np.diag(L0/l)@inv
    lam,u=eigh(a)
    omega=np.sqrt(lam)/TIME
    return omega, sq, inv, u

def envelopes(l,c,ts):
    omega,sq,inv,u=mode_generator(l,c)
    return np.einsum('ik,tk,kj->tij', inv@u, np.exp(-1j*np.outer(ts,omega)), u.T@sq)

def full_trace(l,c,cc,cb,v0,r,ts):
    # full state [14 voltage nodes, 13 currents in ISCALE units], dimensionless time
    vbus=cc@v0/(cb+sum(cc))
    initial=np.r_[v0,vbus,np.zeros(N)]
    cinv=np.linalg.inv(c/C0)
    dv=-cinv@B
    di=np.diag(L0/l)@B.T
    dr=r*TIME/l
    def fn(t,y):
        v,i=y[:N+1],y[N+1:]
        return np.r_[dv@i,di@v-dr*i]
    sol=solve_ivp(fn,(0,ts[-1]/TIME),initial,t_eval=ts/TIME,
                  rtol=2e-12,atol=2e-13,method='DOP853',max_step=.1)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:N+1].T,sol.y[N+1:].T

def analytic_trace(v0,r,ts):
    alpha=r/(2*L0)
    wd=np.sqrt(WD*WD-alpha*alpha)
    wb=np.sqrt(WB*WB-alpha*alpha)
    def factor(w):
        return np.exp((-alpha-1j*w)*ts)*(1+1j*alpha/w)
    # modal analytic signal (real part is exact zero-current voltage trace)
    z=factor(wd)[:,None]*((I-P)@v0)+factor(wb)[:,None]*(P@v0)
    return z

def metrics(l,c):
    omega,sq,inv,u=mode_generator(l,c)
    v=(inv@u*np.exp(-1j*omega*PEAK))@(u.T@sq)
    power=np.abs(v)**2
    spread=float(np.max(np.ptp(power[OFF].reshape(N,N-1),axis=1)))
    ds=float(np.ptp(omega[:-1])/DELTA)
    bf=float((omega[-1]-WB)/WB)
    return dict(dark_spread_fraction=ds,bright_rel_error=bf,
                peak_remote_power_spread=spread,
                low_dark_hz=float(omega[0]/(2*np.pi)),
                high_dark_hz=float(omega[-2]/(2*np.pi)),
                bright_hz=float(omega[-1]/(2*np.pi)),
                joint_gate=bool(ds<=.1 and abs(bf)<=.02 and spread<=.01))

def rows_csv(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,'.13g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})

def main():
    l,c0,cc,cb=nominal()
    c=full_cap(c0,cc,cb)
    ce=effective(c0,cc,cb)
    schur=c[:N,:N]-np.outer(c[:N,N],c[N,:N])/c[N,N]
    schur_err=float(np.max(abs(schur-ce))/C0)
    k=B@np.diag(L0/l)@B.T
    eig=eigh(k,c/C0,eigvals_only=True)
    # One null mode, 13 positive modes.
    fen=np.sqrt(eig[1:])/TIME
    want=np.r_[np.full(12,WD),WB]
    eigerr=float(np.max(abs(fen-want)/want))
    assert abs(eig[0])<1e-10 and eigerr<1e-10 and schur_err<1e-12
    t=np.linspace(0,4*PEAK,121)
    env=envelopes(l,ce,t)
    theoretical=4/N**2*np.sin(DELTA*t/2)**2
    env_err=float(np.max(abs(abs(env[:,OFF])**2-theoretical[:,None])))
    norm_err=float(np.max(abs((abs(env)**2).sum(1)-1)))
    assert env_err<=1e-10 and norm_err<=1e-10
    nr=np.linalg.norm(ce/C0,ord=2)
    mesh=C_B*I+CC**2/(CB+N*CC)*(N*I-np.ones((N,N)))
    mesh_err=float(np.max(abs(mesh-ce))/C0)
    mesh_mode_err=float(np.max(abs(mode_generator(l,mesh)[0]-want)/want))
    assert mesh_err<1e-12 and mesh_mode_err<1e-10
    disconnected=effective(c0,np.zeros(N),cb)
    disconnected_power=float(np.max(abs(envelopes(l,disconnected,t)[:,OFF])**2))
    assert disconnected_power<=1e-20
    waves={"time_s":TS}; cases={}
    for r in (0.,1.8,5.):
        actual,cur=full_trace(l,c,cc,cb,Y0,r,TS)
        closed=analytic_trace(Y0,r,TS)
        err=float(np.max(abs(actual[:,:N]-closed.real)))
        charge_err=float(np.max(abs((actual@(c[N]/C0))-0)))
        # Energy measured in C0*1V² units; monotonic under passive loss.
        energy=.5*np.einsum('ti,ij,tj->t',actual,c/C0,actual)+.5*np.sum(cur**2*(l/L0),axis=1)
        assert err<=1e-8 and charge_err<=1e-8
        assert np.max(np.diff(energy))<1e-8
        peak_i=250 # t* exactly
        cases[str(r)]=dict(max_voltage_error=err,normalized_bus_charge_error=charge_err,
            maximum_energy_increase=float(np.max(np.diff(energy))),energy_retained_at_tstar=float(energy[peak_i]/energy[0]),
            remote_envelope_power_at_tstar=float(abs(closed[peak_i,1])**2),
            remote_voltage_at_tstar=float(actual[peak_i,1]),
            dark_damped_hz=float(np.sqrt(WD**2-(r/(2*L0))**2)/(2*np.pi)),
            bright_damped_hz=float(np.sqrt(WB**2-(r/(2*L0))**2)/(2*np.pi)))
        tag=str(r).replace('.','p')
        for i in (0,1,2,N-1,N): waves[f'R{tag}_node{i+1}_v']=actual[:,i]
        waves[f'R{tag}_energy_relative']=energy/energy[0]
    reduced_real=envelopes(l,ce,TS)[:,:,0].real
    assert np.max(abs(reduced_real-analytic_trace(Y0,0,TS).real))<=1e-10
    impulse=np.linalg.solve(ce,C0*Y0)
    fullimp,_=full_trace(l,c,cc,cb,impulse,0,TS)
    impanalytic=analytic_trace(impulse,0,TS).real
    imperr=float(np.max(abs(fullimp[:,:N]-impanalytic)))
    assert imperr<1e-8
    waves["charge_impulse_input_v"]=fullimp[:,0]; waves["charge_impulse_remote_v"]=fullimp[:,1]
    rows_csv('transient.csv',[{k:float(v[i]) for k,v in waves.items()} for i in range(len(TS))])
    # Unfitted fixed physical frequency drive: full nodal and Schur solutions.
    freqs=np.linspace(3e6,5.5e6,501)
    ac=[]; fulls=[]; reduced=[]
    for f in freqs:
        s=2j*np.pi*f
        yy=s*c+ B@np.diag(1/(1.8+s*l))@B.T
        rhs=np.r_[1e-6*Y0,0.]
        v=np.linalg.solve(yy,rhs)
        vr=np.linalg.solve(s*ce+np.diag(1/(1.8+s*l)),rhs[:N])
        fulls.append(v[:N]); reduced.append(vr)
        ac.append(dict(frequency_hz=float(f),input_v_real=float(v[0].real),input_v_imag=float(v[0].imag),
                       remote_v_real=float(v[1].real),remote_v_imag=float(v[1].imag),
                       bus_v_real=float(v[-1].real),bus_v_imag=float(v[-1].imag)))
    vv=np.array(fulls); vr=np.array(reduced)
    acerr=float(np.max(abs(vv-vr))/np.max(abs(vv)))
    acremote=float(np.max(abs(vv[:,1:]-vv[:,[1]]))/np.max(abs(vv)))
    assert acerr<1e-10 and acremote<1e-10
    rows_csv('ac.csv',ac)
    summary={}
    allrows=[]
    for name,lt,ct in [('catalog',.01,.05),('precision',.01,.01)]:
        rows=[]
        for seed in range(256):
            rng=np.random.default_rng(np.random.SeedSequence([20261225,seed]))
            ll=L0*(1+lt*rng.uniform(-1,1,N))
            cg=C0*(1+ct*rng.uniform(-1,1,N))
            cp=CC*(1+ct*rng.uniform(-1,1,N))
            bus=CB*(1+ct*rng.uniform(-1,1))
            rows.append(dict(scenario=name,seed=seed,**metrics(ll,effective(cg,cp,bus))))
        allrows+=rows
        def stats(key):
            x=[abs(row[key]) for row in rows]; return dict(median=float(np.median(x)),p95=float(np.percentile(x,95)),max=float(max(x)))
        summary[name]=dict(n=len(rows),joint_gate_passes=sum(row['joint_gate'] for row in rows),
            dark_gate_passes=sum(row['dark_spread_fraction']<=.1 for row in rows),
            bright_gate_passes=sum(abs(row['bright_rel_error'])<=.02 for row in rows),
            spread_gate_passes=sum(row['peak_remote_power_spread']<=.01 for row in rows),
            **{key:stats(key) for key in ('dark_spread_fraction','bright_rel_error','peak_remote_power_spread')})
    rows_csv('tolerances.csv',allrows)
    controls={}
    for name,ll,cg,cp,bus,pair in [
        ('nominal',l,c0,cc,cb,None),
        ('L_common_minus1pct',l*.99,c0,cc,cb,None),('L_common_plus1pct',l*1.01,c0,cc,cb,None),
        ('all_C_minus5pct',l,c0*.95,cc*.95,cb*.95,None),('all_C_plus5pct',l,c0*1.05,cc*1.05,cb*1.05,None),
        ('single_10pF_probe',l,c0+1e-11*Y0,cc,cb,None),('all_10pF_probe',l,c0+1e-11,cc,cb,None),
        ('bus_10pF',l,c0,cc,cb+1e-11,None),('one_pair_10pF',l,c0,cc,cb,(0,1,1e-11))]:
        controls[name]=metrics(ll,effective(cg,cp,bus,pair))
    report=dict(protocol_sha256=hashlib.sha256((ROOT/'PROTOCOL.md').read_bytes()).hexdigest(),
        python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
        L_h=L0,C0_f=C0,Cc_f=CC,Cb_f=CB,nominal_dark_cap_f=C_D,nominal_bright_cap_f=C_B,
        dark_hz=WD/(2*np.pi),bright_hz=WB/(2*np.pi),split_hz=DELTA/(2*np.pi),first_peak_s=PEAK,
        mesh_pair_cap_f=CC**2/(CB+N*CC),mesh_ground_cap_f=C_B,
        ideal_peak_remote_envelope_power=4/N**2,ideal_peak_total_remote_envelope_power=48/N**2,
        full_modes_relative_error=eigerr,schur_scaled_error=schur_err,
        envelope_probability_max_error=env_err,envelope_norm_error=norm_err,
        mesh_cap_scaled_error=mesh_err,mesh_modes_relative_error=mesh_mode_err,disconnected_remote_power=disconnected_power,
        loss=cases,impulse_initial_input_v=float(impulse[0]),impulse_initial_remote_v=float(impulse[1]),
        impulse_max_voltage_error=imperr,ac_relative_error=acerr,ac_remote_relative_spread=acremote,
        ac_input_grid_max_hz=float(freqs[np.argmax(abs(vv[:,0]))]),ac_remote_grid_max_hz=float(freqs[np.argmax(abs(vv[:,1]))]),
        tolerance=summary,controls=controls,physical_measurements=False,independent_qualification=False)
    (ROOT/'results.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
