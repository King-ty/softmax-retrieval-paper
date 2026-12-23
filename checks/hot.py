"""Exact coefficient checks for the seven-point interval in Proposition 3 of the preprint.

This checks arithmetic only. The moment interpretation and Taylor bounds
are proved in the accompanying text.
"""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O, since the checks use assertions.")

end = F(1, 2)
t = F(1, 6)
pair = (t*t, 2*t*t - 1, -t)
def moment(j):
    return F(6, 7) * sum(w * x**j for w, x in zip((4, 1, 2), pair))

# Bounds on D/beta from the linear and quadratic exponential bounds.
lo = F(4, 3)*pair[0] + F(2, 3)*pair[1] - 2*pair[2]
hi = lo + F(4, 3)*pair[0]
assert lo == -F(7, 27) and hi == -F(2, 9)
assert pair[2]**2 == F(1, 36) and pair[1]**2/3 == F(289, 972)
assert hi + pair[1]**2*end/3 < 0
assert F(6, 7)*(lo - pair[2]**2*end) > -F(1, 4)
curvature = 2*4*F(6, 7)
loss = F(1, 4)**2 / (2*curvature)
assert loss == F(7, 1536)

# Twice the power sums of the roots of x^3 + a*x^2 + b*x + c.
a, b, c = F(1, 2), -F(1, 16), -F(1, 64)
h = [F(6), -2*a, 2*(a*a - 2*b)]
for j in (3, 4):
    h.append(-a*h[j-1] - b*h[j-2] - c*h[j-3])
assert h == [6, -1, F(3, 4), -F(11, 32), F(13, 64)]
assert moment(0) == h[0] and moment(1) == h[1]

q = [(moment(2)-h[2])/factorial(2),
     (moment(3)-h[3])/factorial(3) - loss,
     (moment(4)-F(6, 5)*h[4])/factorial(4),
     moment(5)/factorial(5)]
assert q == [F(7, 216), -F(8575, 124416), F(76901, 4199040), -F(180361, 33592320)]
assert q[3] < 0 < q[2] and q[1] + 2*q[2]*end < 0
lower = sum(v*end**j for j, v in enumerate(q))
assert lower == F(99635, 53747712) and lower > F(1, 600)
print(f"PASS. Q decreases on [0, 1/2] and Q(1/2) = {lower} > 1/600.")
