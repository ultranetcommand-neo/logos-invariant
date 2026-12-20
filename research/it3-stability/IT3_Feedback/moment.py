"""Trace identities for the 36-body instability argument in PROOF.md."""
import sympy as s
from itertools import product
if not __debug__: raise RuntimeError('Enable assertions')
I=s.eye(3)
a,b,c,d,e=s.symbols('a b c d e')
B=s.Matrix([[a,b,c],[b,d,e],[c,e,-a-d]])
def tf(X):return X-I*X.trace()/3
def norm2(X):return (X.T*X).trace()
assert s.expand(norm2(tf(B*B))-norm2(B)**2/6)==0
Js=[s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]]) for x,y,z in I.tolist()]
assert sum([j*j for j in Js],s.zeros(3))==-2*I
assert sum([j*B*j for j in Js],s.zeros(3))==B
print('PASS traceless square norm and spin contractions')
# Formal trace-log expansion: det(I + 2tJ + t^2 K).
def cyclic(word):return min(word[j:]+word[:j] for j in range(len(word)))
def traces(m):
    D={}
    for k in range(1,2*m+1):
        for seq in product('JK',repeat=k):
            word=''.join(seq)
            if k+word.count('K')!=2*m:continue
            factor=s.Rational((-1)**(m+k)*m*2**word.count('J'),k)
            label=cyclic(word)
            D[label]=D.get(label,0)+factor
    return D
N,T,U=s.symbols('N T U')
q=s.Rational(2,3)
data={'K':-3*N*q,'JJ':-2*N,'KK':T+3*N*q*q,'JJK':2*N*q,'JJJJ':2*N,
      'KKK':U-3*q*T-3*N*q**3,'JJKK':-2*T/3-2*N*q*q,
      'JKJK':T/3-2*N*q*q,'JJJJK':-2*N*q,'JJJJJJ':-2*N}
mom=[]
for m in (1,2,3):
    coeff=traces(m)
    mom.append(s.expand(sum(data[word]*v for word,v in coeff.items())))
    print('S',m,coeff,mom[-1])
assert mom==[2*N,T+20*N/3,U+4*T+136*N/9]
x=s.Symbol('x',nonnegative=True)
gap=s.expand((mom[1]**2-mom[0]*mom[2]).subs({N:36,T:6*x**2,U:6*x**3})/36)
assert s.expand(gap-(x**2-6*x-4)**2-4*(x-6)**2-352)==0
print('PASS lower bound on (S2^2 - S1*S3)/36 is',gap,'>= 352')
pair=s.expand((mom[1]**2-mom[0]*mom[2]).subs({N:18,T:6*x**2,U:6*x**3})/36)
assert s.expand(pair-128-x*x*((x-3)**2+7))==0
print('PASS equal displacement at antipodes, N=18. Moment gap/36 >=',pair,'>=128')
