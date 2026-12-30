"""Rational enclosures for the transition profile. Python 3.10+, assertions on."""
from fractions import Fraction as Q
from math import factorial, isqrt
def at(q):
    l=sum(Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(24))
    return l,l+Q(1,49*q**49)
al,ar=at(5)
bl,br=at(239)
lo,hi=16*al-4*br,16*ar-4*bl
D=10**45
root=isqrt(3*D*D)
def origin(j):
    s=0
    for n in range(321):
        t=Q(6**(j+1)*(-72)**n,(3*n+j+1)*factorial(n))
        s+=t
    return ((s-t)*root/(2*D*hi),(s+Q(1,2**72))*(root+1)/(2*D*lo))
a,b=origin(0),origin(1)
assert Q(355,1000)<a[0]<a[1]<Q(356,1000)
assert Q(258,1000)<b[0]<b[1]<Q(260,1000)
g=[a,b,(Q(0),Q(0))]
for j in range(3,186):
    g.append(tuple(-x/(j*(j-1)) for x in reversed(g[j-3])))
# The first three omitted terms at 8 and the same bound for derivatives.
err=Q(1,10**12)
assert sum(max(map(abs,g[j]))*j*8**(j+1) for j in range(180,183))*2<err
assert 2*8**3*184 < 180*179*180
def enclose(polynomial,x):
    l=r=0
    for m,M in reversed(polynomial[:180]):
        l=l*x+m
        r=r*x+M
    return l-err,r+err
dg=[tuple(i*z for z in pair) for i,pair in enumerate(g) if i]
F=[(Q(1,3),Q(1,3))]+[tuple(z/(i+1) for z in pair) for i,pair in enumerate(g)]
def upper_sq(v):
    return max(map(abs,v))**2
# Include every term of g through index 179 in F.
F179=F[:180]
def profile(x):
    l,r=enclose(F179,x)
    return l+F[180][0]*x**180,r+F[180][1]*x**180
assert upper_sq(enclose(g,Q(1)))+upper_sq(enclose(dg,Q(1))) < Q(3,10)
assert profile(Q(2,3))[1] < Q(625,1000)
# At grid multiples of 1/400 use fixed point on u=x/8. Discard < 1 unit
# per coefficient and per Horner multiplication, rounding out on each side.
scale=10**26
def lower(t):
    return t.numerator//t.denominator
coeff=[(lower(l*8**i*scale),-lower(-r*8**i*scale)) for i,(l,r) in enumerate(F[:181])]
width=3200
lower_bound=scale
upper_bound=0
for k in range(width+1):
    l=r=0
    for u,v in reversed(coeff):
        l=u+(k*l)//width
        r=v-((-k*r)//width)
    lower_bound=min(lower_bound,l)
    upper_bound=max(upper_bound,r)
assert Q(lower_bound,scale)-err-Q(1,800)>0
assert Q(upper_bound,scale)+err+Q(1,800)<Q(32,25)
assert Q(32,25)*Q(5,8)+Q(5,8)**2/2 < 1
print('Transition upper bound at 2/3 below 5/8.')
print('Energy at 1 below 3/10. Profile on [0,8] strictly between 0 and 32/25.')
print('Verified margin', 1-Q(32,25)*Q(5,8)-Q(5,8)**2/2)
