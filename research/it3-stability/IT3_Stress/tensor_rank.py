"""Direction-space TT intensity check and constant-Cartesian orbital rank."""
if not __debug__:raise RuntimeError('Enable assertions')
from sympy import *
from itertools import product
z=symbols('z',real=True);n=Matrix([sqrt(1-z**2),0,z]);P=eye(3)-n*n.T
e=Matrix([1,I,0]);a=Matrix([0,0,1])
for Q in (a*a.T-eye(3)/3,e*a.T+a*e.T,e*e.T):
 H=P*Q*P-P*trace(P*Q)/2
 F=simplify((H*H.xreplace({I:-I})).trace())
 F=simplify(F/(integrate(F,(z,-1,1))/2))
 print(F,[integrate(F*legendre(l,z),(z,-1,1))*(2*l+1)/2 for l in (0,2,4)])
for l in (2,4,6):
 # Cartesian pure-L TT plane-wave harmonic as polynomial
 x,y,z=symbols('x y z');k=Matrix([x,y,z])
 powers=[x**i*y**j*z**(l-i-j) for i in range(l+1) for j in range(l-i+1)]
 a=symbols('a:'+str(5*len(powers)))
 xx,yy,xy,xz,yz=[sum(i*j for i,j in zip(b,powers)) for b in [a[r*len(powers):(r+1)*len(powers)] for r in range(5)]]
 Q=Matrix([[xx,xy,xz],[xy,yy,yz],[xz,yz,-xx-yy]])
 eq=list(Q*k)+[sum(diff(p,x,2) for x in k) for p in [xx,yy,xy,xz,yz]]
 eq=[c for row in eq for c in Poly(row,x,y,z).coeffs()]
 M=linear_eq_to_matrix(eq,a)[0]
 from sympy.polys.matrices import DomainMatrix
 rank=DomainMatrix.from_Matrix(M).rank()
 print(l,M.shape,rank,flush=True)
 assert rank==M.cols
