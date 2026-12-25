"""SGI-002 — deterministic, preregistered geometric coupling development test."""
import csv
import hashlib
import json
import math
import platform
from pathlib import Path
import numpy as np
import scipy

ROOT = Path(__file__).resolve().parent
N = 13
DIMS = (1, 2, 3, 4, 6, 8, 10, 11, 12)
SEEDS = range(32)
REPS = range(16)
BETAS = (1, 2, 4)
SIGMAS = (.01, .03, .10)
DILATIONS = (.90, .95, .99, 1.01, 1.05, 1.10)
BOND_SIGMAS = (.01, .05)
TAU = 12*np.pi/13
UP = np.triu_indices(N, 1)
OFF = ~np.eye(N, dtype=bool)
ARMS = ("simplex", "projected_passive", "projected_active", "projected_attenuation")
KEYS = ("mean_rate", "coupling_cv", "spectral_spread", "shape_dest_spread",
        "shape_transfer", "raw_transfer")
BASE_KEYS = ("rms_distance", "sq_distance_variance", "variance_lower_bound",
             "rms_log_gain", "gain_count_over_1pct", "gain_ratio", "target_rate")

def simplex():
    # Orthonormal basis of the rank-12 zero-sum subspace of R^13.
    b = np.eye(N)[:, :N-1] - np.eye(N)[:, [-1]]
    q, _ = np.linalg.qr(b)
    return (np.eye(N)-np.ones((N,N))/N) @ q / np.sqrt(2)

def distances(x):
    return np.linalg.norm(x[:,None,:] - x[None,:,:], axis=-1)[UP]

def projection(d, seed):
    x = simplex()
    if d == 12:
        return x
    rng = np.random.default_rng(seed)
    q,r = np.linalg.qr(rng.normal(size=(12,12)))
    q *= np.where(np.diag(r)<0,-1,1)
    return x @ q[:,:d] * np.sqrt(12/d)

def normalize_layout(x):
    y=x-x.mean(0)
    return y/np.sqrt(np.mean(distances(y)**2))

def polygon():
    z=2*np.pi*np.arange(N)/N
    return normalize_layout(np.column_stack((np.cos(z),np.sin(z))))

def line():
    return normalize_layout(np.arange(N)[:,None].astype(float))

def lower_bound(d):
    return (12-d)/(13*d)

def geometry(x):
    r=distances(x)
    d=int(np.linalg.matrix_rank(x-x.mean(0)))
    return dict(rms_distance=float(np.sqrt(np.mean(r*r))),
                sq_distance_variance=float(np.var(r*r)),
                variance_lower_bound=float(lower_bound(d)), rank=d)

def weights(x,beta):
    return np.exp(-beta*(distances(x)-1))

def gains(w,kind):
    if kind in ("simplex", "projected_passive"):
        return np.ones_like(w)
    if kind == "projected_active":
        return 1/w
    if kind == "projected_attenuation":
        return np.min(w)/w
    raise ValueError(kind)

def matrix(w):
    m=np.zeros((N,N))
    m[UP]=w; m[(UP[1],UP[0])]=w
    return m

def probabilities(e,v,t):
    u=(v*np.exp(-1j*t*e)) @ v.T
    return np.abs(u)**2

def metrics(w):
    mean=np.mean(w)
    shape=matrix(w)/(12*mean)
    e,v=np.linalg.eigh(shape)
    ps=probabilities(e,v,TAU)
    pr=probabilities(e,v,TAU*mean)
    return dict(mean_rate=float(mean),
                coupling_cv=float(np.std(w)/mean),
                spectral_spread=float(np.ptp(e[:-1])),
                shape_dest_spread=float(np.max(np.ptp(ps[OFF].reshape(N,N-1),axis=1))),
                shape_transfer=float(np.mean(1-np.diag(ps))),
                raw_transfer=float(np.mean(1-np.diag(pr))))

def gain_stats(w,g):
    l=np.log(g)
    return dict(rms_log_gain=float(np.sqrt(np.mean(l*l))),
                gain_count_over_1pct=int(np.count_nonzero(abs(l)>np.log(1.01))),
                gain_ratio=float(g.max()/g.min()),
                target_rate=float(np.mean(w*g)))

def noise_draw(seed,rep,d):
    rng=np.random.default_rng(np.random.SeedSequence([20261225,seed,rep,d]))
    z=rng.normal(size=(N,d))
    z-=z.mean(0)
    return z/np.sqrt(np.mean(np.sum(z*z,axis=1)))

def bond_noise(seed,rep):
    rng=np.random.default_rng(np.random.SeedSequence([20261225,seed,rep,78]))
    z=rng.normal(size=len(UP[0])); z-=z.mean()
    return z/np.sqrt(np.mean(z*z))

def fmt(x):
    if isinstance(x,(float,np.floating)):
        return format(x,'.12g')
    return x

def write_csv(name,rows,fields):
    with (ROOT/name).open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(fields)
        for r in rows:
            w.writerow([fmt(r[k]) for k in fields])

def summarize(rows,fields):
    a={}
    for k in fields:
        vals=np.array([r[k] for r in rows],float)
        a[k]=dict(min=float(vals.min()),median=float(np.median(vals)),
                  p95=float(np.percentile(vals,95)),max=float(vals.max()))
    return dict(n=len(rows),metrics=a)

def baseline():
    layouts=[(f"d{d}",d,s,projection(d,s)) for d in DIMS if d<12 for s in SEEDS]
    layouts += [("d12",12,-1,simplex()),("polygon",2,-1,polygon()),("line",1,-1,line())]
    assert len(layouts)==259
    summaries={}
    tol=1e-10
    bound_slack=[]
    for _,d,s,x in layouts:
        geom=geometry(x)
        assert geom["rank"]==d
        assert abs(geom["rms_distance"]-1)<1e-12
        slack=geom["sq_distance_variance"]-geom["variance_lower_bound"]
        assert slack>=-tol
        bound_slack.append(slack)
    for b in BETAS:
        rows=[]
        groups={}
        for layout,d,s,x in layouts:
            w=weights(x,b)
            geom=geometry(x)
            kinds=("simplex",) if d==12 else ARMS[1:]
            for kind in kinds:
                g=gains(w,kind); m=metrics(w*g)
                if kind!="projected_passive":
                    assert m['coupling_cv']<tol and m['spectral_spread']<tol
                    assert m['shape_dest_spread']<tol
                if kind=="projected_attenuation":
                    assert g.max()<=1+tol and abs(m['mean_rate']-min(w))<tol
                row=dict(layout=layout,dimension=d,seed=s,arm=kind,beta=b,**geom,
                         **gain_stats(w,g),**m)
                rows.append(row)
                groups.setdefault((layout,kind),[]).append(row)
        write_csv(f"baseline_beta{b}.csv",rows,
                  ["layout","dimension","seed","arm","beta","rank",*BASE_KEYS,*KEYS])
        summaries[str(b)]={f"{lay}/{kind}":summarize(rs,BASE_KEYS+KEYS) for (lay,kind),rs in groups.items()}
    polygon_var=geometry(polygon())["sq_distance_variance"]
    assert abs(polygon_var-lower_bound(2))<tol
    x=simplex()
    assert max(abs(distances(x)-1))<1e-12
    assert metrics(weights(x,2))["coupling_cv"]<1e-12
    return dict(layout_count=len(layouts),min_bound_slack=float(min(bound_slack)),
                polygon_variance=polygon_var,polygon_bound=lower_bound(2),
                groups=summaries)

def robustness(kind,levels):
    summaries={}
    row_fields=["seed","rep","arm","level",*KEYS]
    pair_fields=KEYS
    for lev in levels:
        rows=[]; grouped={a:[] for a in ARMS}
        pairs={a:[] for a in ARMS[2:]}
        simplex_bond_diff=[]
        for seed in SEEDS:
            s12=simplex(); p3=projection(3,seed)
            originals=dict(simplex=s12,**{a:p3 for a in ARMS[1:]})
            w0={a:weights(x,2) for a,x in originals.items()}
            gs={a:gains(w0[a],a) for a in ARMS}
            repeats=(-1,) if kind=="dilation" else REPS
            for rep in repeats:
                if kind=="jitter":
                    xx={12:s12+lev*noise_draw(seed,rep,12),
                        3:p3+lev*noise_draw(seed,rep,3)}
                    ww={a:weights(xx[12 if a=="simplex" else 3],2) for a in ARMS}
                elif kind=="dilation":
                    ww={a:weights(x*lev,2) for a,x in originals.items()}
                elif kind=="bond":
                    eps=np.exp(lev*bond_noise(seed,rep))
                    ww={a:w*eps for a,w in w0.items()}
                else:
                    raise ValueError(kind)
                mm={}
                for a in ARMS:
                    m=metrics(ww[a]*gs[a]); mm[a]=m
                    row=dict(seed=seed,rep=rep,arm=a,level=lev,**m)
                    rows.append(row); grouped[a].append(row)
                for a in ARMS[2:]:
                    pairs[a].append({k:mm[a][k]-mm["projected_passive"][k] for k in pair_fields})
                if kind=="dilation":
                    assert mm["simplex"]["coupling_cv"]<1e-12
                if kind=="bond":
                    simplex_bond_diff.extend(abs(mm[a]["coupling_cv"]-mm["simplex"]["coupling_cv"]) for a in ARMS[2:])
        if simplex_bond_diff:
            assert max(simplex_bond_diff)<1e-10
        tag=f"{lev:.2f}".replace(".","p")
        write_csv(f"{kind}_{tag}.csv",rows,row_fields)
        summaries[str(lev)]=dict(arms={a:summarize(rs,KEYS) for a,rs in grouped.items()},
                                paired_engineered_minus_projected_passive={
                                  a:summarize(rs,pair_fields) for a,rs in pairs.items()},
                                max_uniform_baseline_bond_cv_difference=max(simplex_bond_diff,default=None))
    return summaries

def main():
    report=dict(protocol_sha256=hashlib.sha256((ROOT/"PROTOCOL.md").read_bytes()).hexdigest(),
                python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                n=N,reference_test_tau=float(TAU),baseline=baseline(),
                jitter=robustness("jitter",SIGMAS),
                dilation=robustness("dilation",DILATIONS),
                bond=robustness("bond",BOND_SIGMAS),
                modeled_only=True,physical_validation=False,independent_qualification=False)
    (ROOT/"results.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("Completed primary experiment; all frozen-protocol assertions passed.")
    print("Protocol SHA-256:",report["protocol_sha256"])
    print("Baseline layouts:",report["baseline"]["layout_count"])
    print("Minimum variance-bound slack:",report["baseline"]["min_bound_slack"])

if __name__=="__main__":
    main()
