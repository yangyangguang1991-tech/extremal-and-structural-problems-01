"""Exact finite checks for the order-5 index divisibility bound."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
from fractions import Fraction as F

roots = [1, 5, 9, -7, -8]
coefs = [15470, -2856, 455, 3315, -2240]
assert sum(roots) == sum(x**3 for x in roots) == 0

def w(n):
    return sum(c * x**n for c, x in zip(coefs, roots))

assert [w(n) for n in range(9)] == [
    14144, 0, 0, 0, 0, 35642880, 0, 3920716800, 0
]

def S(*terms):
    return sum(F(1, t) for t in terms)

target = F(19, 8)
assert S(1, 2, 3, 4, 6, 8) == target
for T in [
    (1,2,3,5,6,7), (1,3,4,5,6,7,8), (1,2,4,5,6,7,9),
    (1,2,3,6,7,8,10), (1,2,3,5,6,11,12), (1,2,3,5,8,9,10),
    (1,2,3,5,7,10,12), (1,2,3,5,7,8,14)
]:
    assert S(*T) < target
assert target-S(1,2,3,5,6,11,12) == F(1,1320)
assert 4**16 < 13**9
assert F(4,39) > F(64,625)
X = F(3,4)
assert (1-X)*(X**2+F(8,5)*X+F(8,5))**2/9 == F(72361,230400) < F(1,3)
def times(a,b):
    p=[0]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            p[j+k]+=x*y
    return p

# Coefficient identity in the two-quadratic case, degree at most four in each parameter.
for p in range(5):
    for q in range(5):
        f=times(times([1,-p,-q*q],[1,-q,-p*p]),[1,p+q])
        assert f[1]==f[3]==0
        assert f[2]*(p*p+q*q)+2*f[4]==p*q*(p-q)**2

# Exact sign separation for perturbed split polynomials at quarter-integer endpoints.
from math import prod
for k in range(2,25):
    roots=[j for j in range(-(k//2),k//2+1) if j or k%2]
    assert len(roots)==k
    def f(x):
        return prod(x-r for r in roots)+F(1,1000)*(1 if k%2 else x)
    assert all(f(r-F(1,4))*f(r+F(1,4))<0 for r in roots)

# Check polynomial identities on a product grid. Assign weights 1, 2, 5 to
# a, b, e. The term v_t has weighted degree t - 4 and the discriminant
# has weighted degree 6, so nine values in each variable suffice.
for a in range(-4, 5):
    for b in range(-4, 5):
        A, B, C, D = 20, -12*a, 6*b, -2*a*b
        disc = (B**2*C**2 - 4*A*C**3 - 4*B**3*D -
                27*A**2*D**2 + 18*A*B*C*D)
        assert disc == -3456*b*((2*a**2-b)**2 + 4*b**2)
        for e in range(-4, 5):
            v = [0, 0, 0, 0, 1, 0]
            for t in range(6, 13):
                v.append(a*v[-1] - b*v[-2] + a*b*v[-3] -
                         b**2*v[-4] + e*v[-5])
            R = e-a*b**2
            assert v[6:9] == [-b, 0, 0]
            assert v[9:12] == [R, a*R+b**3, (a**2-2*b)*R]
            assert v[12] == a*v[11]-b**4

print("OK")
