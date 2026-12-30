"""Enumerate small zero-sum triples including fractional extreme points."""
from itertools import product, combinations_with_replacement
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError('Enable assertions')

def mass(a,b,c):
    return sum(a[i]*b[j]*c[i^j] for i in range(4) for j in range(4))
def prefix(total):
    return tuple(min(2,max(0,total-2*k)) for k in range(4))

verts=[v for v in product(range(3),repeat=4) if v.count(1)<=1]
n=0
for a,b,c in combinations_with_replacement(verts,3):
    assert mass(a,b,c)<=mass(prefix(sum(a)),prefix(sum(b)),prefix(sum(c)))
    n+=1
print('Unordered triples of vertices',n)

# A prefix may have mass q/x even when x does not divide q.
total=0
for P in [1,2,4,8,16]:
    q=2*P
    for a,b,c in combinations_with_replacement(range(P,2*P+1),3):
        d,e,f=[Q(q,r)-1 for r in (a,b,c)]
        conv=1+d*e+e*f+f*d
        bound=P+Q((a-P)*(b-P)*(c-P),P**2)
        assert conv*(a*b*c)**2==q**2*a*b*c*bound
        assert bound<=min(a,b,c)
        total+=1
print('Dyadic normalization checks',total)
