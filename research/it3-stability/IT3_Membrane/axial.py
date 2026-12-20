"""Resolve the anisotropy-only axial response at every site."""
import sympy as s
from shell import csv,np,X,q,R,r
x,y,z,c2,c4=s.symbols('x y z c2 c4',real=True)
rho2=x*x+y*y+z*z
outer2=s.Rational(3,2)
H2=(3*x*x-rho2)/2
H4=(35*x**4-30*x*x*rho2+3*rho2**2)/8
F=s.diff(outer2*c2*H2+c4*H4,x)
assert s.expand(F-x*(3*c2+(10*x*x-6*rho2)*c4))==0
threshold=s.solve(3+(10*s.Rational(1,8)-6*s.Rational(3,4))*c4,c4)[0]
assert threshold==s.Rational(12,13)
print('Critical chi4/chi2:',threshold)
with open('forces.csv') as f:rows=list(csv.DictReader(f))
data=[]
for name,a,b in [('flat',1,1),('gradient',1/2,3/13),('bending',1/2,9/109)]:
    v=np.array([float(t['ax']) for t in rows if t['term']=='Q_squared_unit' and t['susceptibility']==name])
    exact=q*q*X[:,0]/(35*R**5)*(3*a+(10*X[:,0]**2-6*r**2)*b)
    assert len(v)==36 and np.max(abs(v-exact))<1e-13
    tags=['outward' if h>1e-14 else 'inward' if h< -1e-14 else 'zero' for h in X[:,0]*v]
    counts=[tags.count(t) for t in ('outward','inward','zero')]
    assert counts==([16,16,4] if name=='flat' else [32,0,4])
    print(name,'ratio',b/a,'outward inward zero',counts)
    for i,t in enumerate(tags):data.append([name,i,*X[i],v[i],t])
with open('axial.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow('law site x y z axial_acceleration_per_g direction'.split());w.writerows(data)
