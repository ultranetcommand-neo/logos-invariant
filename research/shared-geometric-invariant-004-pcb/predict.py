#!/usr/bin/env python3
"""SGI-004 pre-measurement predictions. No measured response is used to fit parameters."""
import argparse, csv, json, pathlib
import numpy as np
DIR=pathlib.Path(__file__).resolve().parent
N=13
def cap_matrix(c0,cc,cb):
    return np.diag(c0+cc)-np.outer(cc,cc)/(cb+cc.sum())
def modes(l,c0,cc,cb):
    # Hermitian similarity to the generalized LC eigenproblem.
    k=np.diag(1/np.sqrt(l))
    eig=np.linalg.eigvalsh(k@np.linalg.solve(cap_matrix(c0,cc,cb),k))
    return np.sqrt(eig)/(2*np.pi)
def response(freq,l,c0,cc,cb,r,drive=0,observe=1,rs=10050.,probe_c=1e-12,probe_r=1e6):
    """Full 14-node phasor admittance; source 1 V peak, probe loading explicit."""
    w=2*np.pi*freq; s=1j*w
    y=np.zeros((14,14),complex)
    y[:N,:N]=np.diag(1/(r+s*l)+s*(c0+cc))
    y[:N,N]=-s*cc; y[N,:N]=-s*cc
    y[N,N]=s*(cb+cc.sum())
    for j in {drive,observe}: y[j,j]+=1/probe_r+s*probe_c
    y[drive,drive]+=1/rs
    b=np.zeros(14,complex); b[drive]=1/rs
    return np.linalg.solve(y,b)
def load_values(path):
    if path is None:
        return np.full(N,1e-6),np.full(N,1e-9),np.full(N,1e-9),1e-9,np.full(N,1.8)
    d=json.loads(pathlib.Path(path).read_text())
    vals=[np.array(d[k],float) for k in ('L_H','C0_F','Cc_F','R_series_ohm')]
    if any(v.shape!=(N,) or not np.isfinite(v).all() or np.any(v<=0) for v in vals):
        raise ValueError('Expected 13 finite positive independently measured quantities per array')
    cb=float(d['Cb_F'])
    if not np.isfinite(cb) or cb<=0: raise ValueError('Cb must be positive')
    return *vals[:3],cb,vals[3]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--components',help='JSON of independently measured components, frozen before response capture')
    ap.add_argument('--out',default=str(DIR/'checks/prediction'))
    args=ap.parse_args()
    l,c0,cc,cb,r=load_values(args.components)
    out=pathlib.Path(args.out);out.mkdir(parents=True,exist_ok=True)
    f=modes(l,c0,cc,cb); control=modes(l,c0,cc,10*cb)
    nominal=not args.components
    report={'schema':'sgi004.premeasurement_prediction.v1','input':'nominal illustrative DCR; not measured' if nominal else 'user-supplied independent component metrology',
            'model':'lumped 14-node admittance; lossless modes separately; no EM, ESR or fixture de-embedding',
            'modes_Hz':[float(x) for x in f],'bright_Hz':float(f[-1]),'dark_min_Hz':float(f[0]),'dark_max_Hz':float(f[-2]),
            'first_nominal_envelope_max_s':float(0.5/(f[-1]-f[-2])) if nominal else None,
            'control_Cb_F':10*cb,'control_modes_Hz':control.tolist(),
            'source_peak_V':1.0,'source_total_series_ohm':10050.0,'probe_each_F':1e-12,'probe_each_ohm':1e6,
            'physical_measurement':False}
    if nominal:
        # All capacitors ±5% and inductors ±1%; positive energy matrix order
        # gives rigorous lossless lumped-model bounding factors for every eigenfrequency.
        report['catalog_corner_frequency_multipliers']=[1/np.sqrt(1.01*1.05),1/np.sqrt(.99*.95)]
        report['catalog_dark_interval_Hz']=[float(f[0]/np.sqrt(1.01*1.05)),float(f[-2]/np.sqrt(.99*.95))]
        report['catalog_bright_interval_Hz']=[float(f[-1]/np.sqrt(1.01*1.05)),float(f[-1]/np.sqrt(.99*.95))]
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    with (out/'ac_sweep.csv').open('w',newline='') as fp:
        wr=csv.writer(fp); wr.writerow(['frequency_Hz','drive_real_V_per_V','drive_imag_V_per_V','observe_real_V_per_V','observe_imag_V_per_V','bus_real_V_per_V','bus_imag_V_per_V'])
        for freq in np.linspace(2.8e6,5.8e6,601):
            z=response(freq,l,c0,cc,cb,r)
            wr.writerow([f'{freq:.1f}',*[f'{x:.10e}' for j in [0,1,13] for x in [z[j].real,z[j].imag]]])
    print(json.dumps(report,indent=2))
if __name__=='__main__': main()
