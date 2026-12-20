"""Exact sign of the induced tangent at the midpoints for any passive
isotropic shell with nonnegative nonincreasing susceptibility at degrees >=4."""
import sympy as s
import csv
from itertools import permutations,product
if not __debug__:raise RuntimeError('Assertions required')
def orbit(t):
    return sorted({tuple(u*v for u,v in zip(a,b)) for a in permutations(t)
                   for b in product((1,-1),repeat=3)},reverse=True)
def dot(a,b):return sum(i*j for i,j in zip(a,b))
z=s.symbols('z')
def scaled(l,seed):
    # sqrt(6) times unit susceptibility contribution to the U acceleration.
    points=orbit(seed);D=dot(seed,seed)
    alpha2=s.Rational(D,24)
    deriv=s.Poly(s.diff(s.legendre(l,z),z),z)
    ans=0
    for point in points:
        a=dot(point,(2,1,1));b=dot(point,(-1,1,1))
        y=s.Rational(a*a,6*D)
        p=sum(coef*y**((power-1)//2) for (power,),coef in deriv.terms())
        ans+=a*b*p
    return s.Rational(4,9*D*(2*l+1))*alpha2**(l//2)*ans
rows=[]
for seed in [(2,2,0),(2,1,1)]:
    acc=s.S.Zero
    for l in range(2,26,2):
        val=scaled(l,seed)
        acc+=val
        if l==2:assert val==0
        else:assert acc>0
        rows.append([str(seed),l,str(val),str(acc),float(val/s.sqrt(6)),float(acc/s.sqrt(6))])
    # |gradient P_l| <= sqrt(l(l+1)/2) <= l by the addition theorem.
    # sqrt(6)/(R^2 r_S) < 2, l/(2l+1) < 1/2.
    y=s.Rational(dot(seed,seed),24)
    bound=len(orbit(seed))*y**13/(1-y)
    print(seed,'scaled partial sum',float(acc),'scaled tail <=',float(bound))
    assert acc>bound
print('PASS every partial sum from degree 4 is strictly positive. Abel summation applies.')
with open('partial_sums.csv','w',newline='') as out:
    w=csv.writer(out);w.writerow(['orbit','degree','sqrt6_times_term','sqrt6_times_partial','term','partial']);w.writerows(rows)
