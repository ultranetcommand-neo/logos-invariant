"""SGI-001: run frozen protocol; no external data or fitting."""
import csv
import hashlib
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from math import comb

ROOT = Path(__file__).resolve().parent
N = 13
TAU = np.linspace(0, 6*np.pi, 121)
X = np.array([[0, 1], [1, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)
SM = np.array([[0, 0], [1, 0]], complex)  # QuTiP sigmam convention
I = np.eye(2, dtype=complex)
B = np.array([[[1,0],[0,0]], [[0,1],[0,0]],
              [[0,0],[1,0]], [[0,0],[0,1]]], complex)


def probs(m, ts=TAU):
    d, v = np.linalg.eigh(m)
    u = np.einsum('ik,tk,jk->tij', v, np.exp(-1j*ts[:, None]*d), v)
    return np.abs(u)**2


def cycle(order):
    m = np.zeros((N, N))
    for i, j in zip(order, np.roll(order, -1)):
        m[i, j] = m[j, i] = .5
    return m


def metrics(m, p, ref):
    other = p[:, ~np.eye(N, dtype=bool)].reshape(len(TAU), N, N-1)
    e = np.linalg.eigvalsh(m)
    return dict(row_sum_error=float(np.max(abs(m.sum(1)-1))),
                symmetric_error=float(np.max(abs(m-m.T))),
                nonprincipal_eigenvalue_spread=float(np.ptp(e[:-1])),
                destination_spread_max=float(np.max(np.ptp(other, axis=2))),
                full_probability_rms_difference=float(np.sqrt(np.mean((p-ref)**2))),
                max_total_transfer_on_grid=float(np.max(1-np.diagonal(p, axis1=1, axis2=2))),
                spectrum=e.tolist())


def full_xy(m):
    # Independently assemble bit-basis exchange Hamiltonian on all 2^13 states.
    states = np.arange(1<<N, dtype=np.int64)
    rows, cols, vals = [], [], []
    for i in range(N):
        for j in range(i+1,N):
            if m[i,j] == 0:
                continue
            keep = states[((states>>i) & 1) != ((states>>j) & 1)]
            rows.extend(keep ^ ((1<<i)|(1<<j)))
            cols.extend(keep)
            vals.extend(np.full(len(keep), m[i,j]))
    h = coo_matrix((vals,(rows,cols)),shape=(len(states),len(states))).tocsr()
    initial=np.zeros(len(states),complex); initial[1]=1
    a = expm_multiply(-1j*h,initial,start=TAU[0],stop=TAU[-1],
                      num=len(TAU),endpoint=True,traceA=0.)
    occupations=np.abs(a[:, 1<<np.arange(N)])**2
    leakage=np.max(abs(1-occupations.sum(1)))
    return occupations, float(leakage), int(h.nnz)


def geometry_experiment():
    points=(np.eye(N)-np.ones((N,N))/N)/np.sqrt(2)
    dist=np.linalg.norm(points[:,None,:]-points[None,:,:],axis=2)
    adj=np.isclose(dist,1,atol=1e-12,rtol=0).astype(float)
    m=adj/12
    p=probs(m)
    off=4/N**2*np.sin(N*TAU/(2*(N-1)))**2
    analytic=np.broadcast_to(off[:,None,None],p.shape).copy()
    analytic[:,np.arange(N),np.arange(N)]=1-(N-1)*off[:,None]
    err=float(np.max(abs(analytic-p)))
    occ, leakage, nnz=full_xy(m)
    cross=float(np.max(abs(occ-p[:,:,0])))
    arms={"simplex":metrics(m,p,p),"ring":metrics(cycle(np.arange(N)),probs(cycle(np.arange(N))),p)}
    for seed in range(16):
        rng=np.random.default_rng(seed)
        r=sum(cycle(rng.permutation(N)) for _ in range(4))/4
        w=.5*m+.5*r
        arms[f"weighted_seed_{seed:02d}"]=metrics(w,probs(w),p)
    # Collinear coordinates with engineered equal (not distance-only) couplings.
    line=np.arange(N,dtype=float)[:,None]
    line_dist=abs(line-line.T)
    engineered=(line_dist>0).astype(float)/(N-1)
    collinear_error=float(np.max(abs(probs(engineered)-p)))
    # Non-uniqueness of physical time scale: M and 2M at half times.
    scale_error=float(np.max(abs(probs(2*m,TAU/2)-p)))
    rank=int(np.linalg.matrix_rank(points))
    spectrum=np.linalg.eigvalsh(m)
    spectrum_error=float(np.max(abs(spectrum-np.array([-1/12]*12+[1.]))))
    assert rank==12 and np.sum(adj)==156
    assert err<=1e-10 and spectrum_error<=1e-10 and cross<=1e-9
    assert arms['simplex']['destination_spread_max']<=1e-10
    assert arms['ring']['destination_spread_max']>1e-3
    assert max(a['row_sum_error'] for a in arms.values())<1e-12
    assert leakage<=1e-9 and collinear_error<=1e-12 and scale_error<=1e-12
    with (ROOT/'transport.csv').open('w', newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['tau','analytic_nonorigin','simplex_return','simplex_each_destination','ring_near','ring_far','xy_site_1'])
        ring=probs(cycle(np.arange(N)))
        for i,t in enumerate(TAU):
            writer.writerow([float(t),float(off[i]),float(p[i,0,0]),float(p[i,1,0]),
                             float(ring[i,1,0]),float(ring[i,6,0]),float(occ[i,1])])
    return dict(rank=rank, vertices=N, edges=int(np.sum(adj)//2),
                triangles=comb(N,3), five_faces=comb(N,6),
                edge_length_max_error=float(np.max(abs(dist[adj.astype(bool)]-1))),
                spectrum_max_error=spectrum_error, analytic_probability_max_error=err,
                full_xy_probability_max_error=cross, full_xy_hilbert_dimension=1<<N,
                full_xy_nnz=nnz, full_xy_leakage=leakage,
                collinear_rank=int(np.linalg.matrix_rank(line-line.mean())),
                collinear_engineered_probability_error=collinear_error,
                doubled_coupling_half_time_error=scale_error,
                analytic_peak_total_transfer=4*(N-1)/N**2,
                analytic_peak_tau=np.pi*(N-1)/N, arms=arms)


def channel(ts, refinement=1):
    # E_t on all four matrix units; solve linear Lindblad ODE, not full 512x512 density.
    rate=.04
    def fun(t,y):
        b=y.reshape(4,2,2)
        h=.05*Z+.025*X*(np.sin(2*np.pi*197*t)-.06*np.sin(2*np.pi*121.6*t))
        d=SM.conj().T@SM
        return (-1j*(h@b-b@h)+rate*(SM@b@SM.conj().T-.5*(d@b+b@d))).reshape(-1)
    sol=solve_ivp(fun,(float(ts[0]),float(ts[-1])),B.reshape(-1),
                  t_eval=ts,method="DOP853",rtol=1e-10/refinement,atol=1e-12/refinement,
                  max_step=1/(197*8*refinement))
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y.T.reshape(len(ts),4,2,2)


def ghz_expect(b,o,n,coherent,collective):
    tr=np.trace(b,axis1=-2,axis2=-1)
    obs=np.trace(o@b,axis1=-2,axis2=-1)
    # tr[(O⊗I...I) E⊗N(|a...a><b...b|)] or global O⊗N.
    terms=obs*tr**(n-1)*n/2 if collective else obs**n
    return .5*(terms[:,0]+terms[:,3]+(terms[:,1]+terms[:,2] if coherent else 0))


def ghz_experiment():
    ts=np.linspace(0,10,500)
    b=channel(ts)
    exp={}
    for name,o,coll in [('Jx',X,True),('Jz',Z,True),('X9',X,False)]:
        for label,coh in [('ghz',True),('mixture',False)]:
            v=ghz_expect(b,o,9,coh,coll)
            assert np.max(abs(v.imag))<1e-8
            exp[name+'_'+label]=v.real
    errs={q:float(np.max(abs(exp[q+'_ghz']-exp[q+'_mixture']))) for q in ['Jx','Jz','X9']}
    short=np.linspace(0,.05,101)
    convergence=float(np.max(abs(channel(short)-channel(short,2))))
    trace_error=float(np.max(abs(np.trace(b,axis1=-2,axis2=-1)-np.array([1,0,0,1]))))
    assert max(errs['Jx'],errs['Jz'])<=1e-8
    assert abs(exp['X9_ghz'][0]-exp['X9_mixture'][0]-1)<=1e-10
    assert convergence<1e-8 and trace_error<1e-8
    with (ROOT/'ghz.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n'); names=list(exp)
        writer.writerow(['time_s']+names)
        writer.writerows([[float(t)]+[float(exp[n][i]) for n in names] for i,t in enumerate(ts)])
    return dict(qubits=9, hilbert_dimension=512, samples=len(ts),
                max_differences=errs, x9_initial_ghz=float(exp['X9_ghz'][0]),
                x9_initial_mixture=float(exp['X9_mixture'][0]),
                short_window_channel_convergence_error=convergence,
                channel_trace_error=trace_error,
                explicit_pair_interactions=0, explicit_250_site_bath=False,
                output_sampling_hz=float(1/(ts[1]-ts[0])))


def main():
    result=dict(protocol_sha256=hashlib.sha256((ROOT/'PROTOCOL.md').read_bytes()).hexdigest(),
                python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                geometry=geometry_experiment(),ghz=ghz_experiment(),
                status="SCOPED_COMPUTATIONAL_CHECKS_PASS",
                physical_validation=False,independent_qualification=False)
    (ROOT/'results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('geometry','ghz')},indent=2))
    print('Geometry errors:', {k:v for k,v in result['geometry'].items() if 'error' in k})
    print('GHZ:',result['ghz'])

if __name__=='__main__':
    main()
