"""Two separated mixing laws with matched polynomial moments."""
from math import comb
from fractions import Fraction as Q

for n in [6,12,24,48,96]:
    d=2**(n-1)
    signed=[(-1)**j*comb(n,j) for j in range(n+1)]
    w=[Q(n+2*j,6*n) for j in range(n+1)]
    assert sum(x for x in signed if x>0)==d
    assert sum(x*z for x,z in zip(signed,w) if x>0)==Q(d,3)
    v=signed.copy()
    for k in range(n):
        assert sum(v)==0
        v=[z*(n+2*j) for j,z in enumerate(v)]
    assert sum(v)!=0
    norm=0
    cumul=0
    for j,q in enumerate(signed[:-1]):
        cumul+=q
        norm+=abs(cumul)
    assert norm==d
    # Exact comparison of the two angular densities on a rational mesh.
    def density(x,p):
        return 2*p**2*(1-p)**2/(x*(1-p)+(1-x)*p)**3
    gap=max(abs(sum(q*density(Q(i,16),p) for q,p in zip(signed,w))/d) for i in range(17))
    # Beyond degree n-5 the denominator series starts at n-4.
    r=n-4
    tail=Q(2*r*r+10*r+16,2**(r+1))
    assert 0<gap<=108*tail
    print(n,Q(2,3*n),n-1,format(float(gap),".8e"))
