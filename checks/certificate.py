"""Exact rational certificate, d=4, n=7, beta=1/2. No optimizer or float operations."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O, since the checks use assertions.")

def P(x):
    return 64*x**3+32*x**2-4*x-1

def ex(x):   # rigorous enclosure of exp(x) for |x| <= 1
    assert abs(x) <= 1
    n=12
    val=sum(x**i / factorial(i) for i in range(n+1))
    err=Q(3,factorial(n+1))*abs(x)**(n+1)
    return val-err,val+err

# Root intervals for the 3 distinct off-diagonals of the harmonic seven-point frame.
bounds=[(Q(a,10**6),Q(a+1,10**6)) for a in (-561745,-138740,200484)]
assert all(P(a)*P(b)<0 for a,b in bounds)
assert all(bounds[j][1]<bounds[j+1][0] for j in range(2))
harm_lo=2*sum(ex(a/2)[0] for a,b in bounds)
harm_hi=2*sum(ex(b/2)[1] for a,b in bounds)
assert harm_hi < Q(55871,10000)
# convex mean energy per row of the one-height family, t in [0,1].
t=Q(17274,100000)
l1,u1=ex(t*t/2)
l2,u2=ex(t*t-Q(1,2))
l3,u3=ex(-t/2)
F_lo=Q(6,7)*(4*l1+l2+2*l3)
der_lo=Q(6,7)*(4*t*l1+2*t*l2-u3)
der_hi=Q(6,7)*(4*t*u1+2*t*u2-l3)
abs_der=max(abs(der_lo),abs(der_hi))
assert F_lo>Q(558817,100000)
assert abs_der<Q(1,10000)
assert F_lo-abs_der>Q(5588,1000)
assert F_lo-abs_der-harm_hi>Q(9,10000)
# Decimal brackets are rounded outward with integers.
def bracket(low,high):
    s=10**11
    return f'[{low*s//1}/{s}, {-((-high*s)//1)}/{s}]'
print('harmonic row:',bracket(harm_lo,harm_hi))
print('F at t0:',bracket(F_lo,Q(6,7)*(4*u1+u2+2*u3)))
print('derivative at t0:',bracket(der_lo,der_hi))
print('PASS: harmonic < 5.5871 < 5.5880 < all two-height maxima.')
