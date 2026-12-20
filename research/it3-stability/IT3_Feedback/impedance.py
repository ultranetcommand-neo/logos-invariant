"""Unit-transfer diagnostic. All quantities are dimensionless.
Regular interior separated scalar radial problem in units R=1, time R/c.
For a hypothetical nonzero trace, compute d_r(log f) and d_{s^2} at s=0.
This is a field admittance, not a statement that a new trace is permitted."""
import mpmath as m
m.mp.dps = 48
L=m.sqrt(3)*(3+2*m.sqrt(2))
def sph(l,x):
    return m.sqrt(m.pi/(2*x))*m.besseli(l+m.mpf('.5'),x)
def D(l,h):
    x=m.sqrt(L**2+h)
    return l+x*sph(l+1,x)/sph(l,x)
print('degree  D(0)  dD/d(s^2)  dD/d(s^2)/D(0)   D(i*omega_b*R/c)')
R=243*m.sqrt(3)*149597870700
T_b=m.mpf('24.545')*m.mpf('1836.15267')*86400
w=2*m.pi*R/(299792458*T_b)
print('w_b R/c=',m.nstr(w,14))
for l in (0,1,2,3,4,5,6,7,8,12):
    d=D(l,0)
    h=(L**2+l*(l+1)-d*(d+1))/(2*L**2)
    j=m.quad(lambda r:r*r*(sph(l,L*r)/sph(l,L))**2,[0,1])
    assert abs(h-j)<m.mpf('1e-42')
    assert abs(h-m.diff(lambda s2:D(l,s2),0))<m.mpf('1e-42')
    print(l,*[m.nstr(a,15) for a in (d,h,h/d,D(l,-w*w))])
print('flat trace susceptibility ratio chi4/chi2',m.nstr(D(2,0)/D(4,0),16))
print('minimum conditional M0 per Gamma zeta^2 if matching the slow pulse, nonnegative K0:', m.nstr(D(0,-w*w)/(w*w),13))
print('D2/D4 at the slow pulse',m.nstr(D(2,-w*w)/D(4,-w*w),14))
print('minimum added K4 per Gamma zeta^2 without K2 needed at sign threshold',m.nstr(13*D(2,0)/12-D(4,0),14))
# Unit radial source rho^l with zero Dirichlet trace gives h=(f_l-rho^l)/z^2.
# This tests the Green identity. It is not an assumption about the physical TT source.
print('Normalized normal derivative for a regular rho^l source, zero trace')
for l in (2,4,6):
    for label,k in [('static',m.mpf(0)),('breathing',-w**2)]:
        z=m.sqrt(L**2+k)
        integral=m.quad(lambda t:t**(l+2)*sph(l,z*t)/sph(l,z),[0,1])
        assert abs(integral-(D(l,k)-l)/z**2)<m.mpf('1e-42')
        print(l,label,m.nstr(integral,15))
