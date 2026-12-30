"""Rational checks for the two-thirds variance proof. No external libraries."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")

# A separate check of the polynomial identity before majorization.
def elem(x, j):
    return sum(prod(v) for v in combinations(x,j))

for m in range(2,10):
    x = [Q((i+3)**3 % 31-15,17) for i in range(m)]
    b = [elem(x,j)/comb(m,j) for j in range(m+1)]
    for j in range(2,m+1):
        s = 0
        for k,l in combinations(range(m),2):
            y = [v for i,v in enumerate(x) if i not in (k,l)]
            s += (x[k]-x[l])**2 * elem(y,j-2)
        assert b[1]*b[j-1]-b[j] == s/(m*j*comb(m,j))
print("Symmetric differences checked for degrees 3 through 10")

A = Q(3, 4)
def bound(m):
    return A**(m+1)+sum(j*A**j for j in range(2,m+1))/m
assert max(bound(m) for m in range(9,13)) == bound(9) < Q(981,1000)
assert A/(13*(1-A)**2) < Q(982,1000)
assert Q(10**18,9**27) < Q(1,1000)**2
assert Q(982,1000)+(1+A)*Q(1,1000)<1
assert Q(4,27)<Q(39,100)**2
print("The bound for m at least nine is strict")
rows = [(40,54,110),(22,36,62),(14,26,26),(11,22,7),(8,18,2),(7,16,1),(5,13,1)]
for m,(it,ic,ii) in enumerate(rows,2):
    t,c,I=Q(it,100),Q(ic,100),Q(ii,1000)
    n=m+1
    assert ((A+(m-1)*t)/m)**m < Q(1,n**(m-1))
    assert c**3 < t**2
    assert n**(2*m)*((1-c)/m)**(3*m) < I**2
    D=sum(((A-1+Q(j,m))*A**j for j in range(2,m)),Q(0))
    U=A**2+D-2*A**2/m+A**2/(m-1)+I+Q(m-1,4)*(A**m+I)**2
    V=A**2+Q(m,2*(m-1))*(D+Q(39,100)*A**(m+1))+(1+A)*I
    assert U<Q(953,1000) and V<Q(940,1000)
    print("m",m,"t >",t,"mass >",c,"|J| <",I,"U",U,"V",V)
a=Q(699,1000)
L,E=Q(584,1000),Q(166,1000)
assert L**2 < a**3 < Q(5845,10000)**2
assert (1-a)**3 < Q(1653,10000)**2 < E**2
assert Q(5845+1653,10000)<A
assert E/L < Q(285,1000)
assert 3*E<L and Q(3,4)*E/(L-E/2)<Q(1,2)
assert E<Q(1,6)
assert 1-Q(1285,7000)>Q(816,1000)
assert Q(816,816-285)<Q(155,100)
assert (Q(155,100)+7*E)/6<Q(46,100)
assert 1-Q(46,54)>Q(14,100)
assert Q(7**12,6**18) < Q(12,1000)**2
print("The isolated-root estimates are strict")
