"""Rational interval proof for seven points. Run with Python 3, no packages.

Compare the harmonic row to every two-height design, not just stationary
designs or a sampled grid. See Appendix A of the preprint for the reduction to cell tests.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run without -O, since the checks use assertions.")

S = 10**14
N = 16
GAP = Q(1, 10000)
DELTA = Q(1, 25000)

def floor(x, scale=S):
    return Q((x * scale).__floor__(), scale)

def exp_bounds(x):
    """Horner evaluation of sum x^j/j! as integers, outward rounding."""
    assert abs(x) <= 1
    p, q = x.numerator, x.denominator
    num = den = 1
    for j in range(N, 0, -1):
        den *= j*q
        num = den + p*num
    assert den == factorial(N)*q**N
    # 3/17! < 1/S for the remainder, plus one unit for rounding.
    assert 3*S < factorial(N+1)
    m = num*S//den
    return Q(m-1, S), Q(m+2, S)

def root_bounds(x):
    assert 0 < x <= 1
    m = isqrt((x.numerator*S*S)//x.denominator)
    return Q(m, S), Q(m+1, S)

def cubic(x):
    return 64*x**3 + 32*x**2 - 4*x - 1

def upper_root(a):
    lo, hi = Q(a, 10**6), Q(a+1, 10**6)
    assert cubic(lo)*cubic(hi) < 0
    for _ in range(24):
        mid = (lo+hi)/2
        if cubic(mid)*cubic(lo) > 0:
            lo = mid
        else:
            hi = mid
    return hi

roots = [upper_root(a) for a in (-561745, -138740, 200484)]

@lru_cache(None)
def harmonic_upper(b):
    return 2*sum(exp_bounds(b*x)[1] for x in roots)

def threshold(r):
    # The series merely proposes a rational witness. Certify it separately.
    delta = 1 - harmonic_upper(r)/6
    t = floor(sum(delta**j/j for j in range(1, 9))/r, 10**9)
    assert 6*exp_bounds(-r*t)[0] > harmonic_upper(r)
    return t - DELTA

def exp_range(l, r, low, high):
    return (exp_bounds(min(l*low, r*low))[0],
            exp_bounds(max(l*high, r*high))[1])

def cell(l, r, tied):
    u = threshold(r)
    assert Q(3, 25) < u < 1 and 4*4*u > 1
    v = u if tied else Q(21, 125)
    if tied:
        assert 2*u*(4+2*exp_bounds(-r)[0]) > 1
        c0 = c1 = u*u
        loss = 0
    else:
        a0, a1 = root_bounds(1-u*u)
        b0, b1 = root_bounds(1-v*v)
        c0, c1 = 1-a1*b1, 1-a0*b0
        e0, e1 = exp_range(l, r, c0, c1)
        f0, f1 = exp_range(l, r, 2*c0-1, 2*c1-1)
        g0, g1 = exp_range(l, r, c0-v*(1+u), c1-v*(1+u))
        # Enclose P_v/beta, then use the uniform curvature lower bound.
        left = (4*e0+2*f0+g0)*a0*v/b1 - (1+u)*g1
        right = (4*e1+2*f1+g1)*a1*v/b0 - (1+u)*g0
        assert left <= right and c0 > 0 and b0 > 0
        derivative = r*max(abs(left), abs(right))
        loss = derivative**2/(2*4*l*a0)
    # Lower the three deficits, then take the beta tangent at l.
    deficits = [(4, c0), (1, 2*c0-1), (1, c0-v*(1+u))]
    lower = [(w, d, exp_bounds(l*d)[0]) for w, d in deficits]
    for x in (l, r):
        assert all(1+(x-l)*d > 0 for w, d, e in lower)
        tangent = sum(w*e*(1+(x-l)*d) for w, d, e in lower)
        assert tangent - loss - harmonic_upper(x) > GAP, (l, r, tied)

assert Q(5, 2)*DELTA == GAP
for tied, end in ((False, 750), (True, 930)):
    for i in range(500, end):
        cell(Q(i, 1000), Q(i+1, 1000), tied)
    print("PASS:", "tied" if tied else "free", f"[1/2, {Q(end,1000)}],",
          end-500, "closed cells, gap >", GAP)
