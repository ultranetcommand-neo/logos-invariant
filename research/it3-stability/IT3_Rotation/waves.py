"""Regular scalar radial problem, using the displayed Dirichlet condition.
Natural frequencies and exact imposed frequencies are tested separately."""
import csv
import numpy as np
from scipy.special import spherical_jn
from scipy.optimize import brentq
import mpmath as mp
from scales import LAMBDA as L,CLOCK,PERIOD
if not __debug__:raise RuntimeError('Enable assertions')
mp.mp.dps=60
Lmp=mp.sqrt(3)*(3+2*mp.sqrt(2))
def root_list(ell,step):
    x=np.arange(.01,1001*L+10,step)
    f=spherical_jn(ell,x)
    ii=np.where(f[1:]*f[:-1]<0)[0]
    return np.array([brentq(lambda a:spherical_jn(ell,a),x[j],x[j+1],xtol=1.e-14) for j in ii])
def main():
    natural=[];locks=[];expanded=[]
    for ell in [2,4,6]:
        roots=root_list(ell,np.pi/8)
        again=root_list(ell,np.pi/16)
        assert roots.shape==again.shape and max(abs(roots-again))<1.e-11
        assert np.max(abs(roots*spherical_jn(ell,roots)))<1.e-11
        freqs=np.hypot(roots/L,1)
        for j,(a,f) in enumerate(zip(roots,freqs),1):
            if f<=1000:natural.append([ell,j,a,f,CLOCK*f,2*ell+1])
            if j<=24:
                for m in range(-ell,ell+1):
                    for sign in [-1,1]:
                        expanded.append([ell,j,m,sign,m+sign*f,(m+sign*f)*CLOCK])
        group=[]
        for n in range(2,1001):
            x=L*np.sqrt(n*n-1)
            j=np.argmin(abs(freqs-n))
            f=freqs[j]
            assert 0<j<len(freqs)-1 and abs(f-n)>1e-10
            row=[ell,n,x,spherical_jn(ell,x),j+1,roots[j],f,f-n,(f-n)/n]
            locks.append(row)
            group.append(row)
        best=min(group,key=lambda row:abs(row[7]))
        for row in (group[0],best):
            a=mp.besseljzero(mp.mpf(ell)+mp.mpf('.5'),int(row[4]))
            df=mp.sqrt(1+(a/Lmp)**2)-int(row[1])
            assert abs(df-row[7])<mp.mpf('1e-12')
            print('ell',ell,'n',row[1],'p',row[4],'detuning in clock units',mp.nstr(df,16))
    for name,keys,rows in [
        ('wave_radial.csv','ell p zero omega_over_clock omega_rad_per_s scalar_multiplicity',natural),
        ('wave_rotating.csv','ell p m sign imag_lambda_over_clock imag_lambda_rad_per_s',expanded),
        ('wave_lock.csv','ell n required_x j_at_x nearest_p zero natural_over_clock detuning_over_clock fractional_detuning',locks)]:
        with open(name,'w',newline='') as stream:
            w=csv.writer(stream)
            w.writerow(keys.split());w.writerows(rows)
    print(len(natural),'natural radial branches through 1000 times the clock frequency, with',
          sum(row[-1] for row in natural),'angular components per frequency sign.')
    print(len(locks),'lock tests. At ell=4, n=2, j_l=',locks[999][3])
    best=min(expanded,key=lambda row:abs(row[4]))
    assert best[0:2]==[6,3] and abs(best[2])==2
    assert min(row[3] for row in natural if row[1]==25)>6.1
    nearest=abs(best[4])
    print('Minimum rotating frequency magnitude (clock units)',nearest)
    print('Unforced phase slip per clock period, degrees',360*nearest)
    print('Full slip in days',PERIOD/86400/nearest)
if __name__=='__main__':main()
