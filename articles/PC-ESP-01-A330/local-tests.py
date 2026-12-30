"""Independent integer checks for the small-period Beatty reductions."""
from fractions import Fraction as Q
from math import gcd,isqrt
def U(q,r):return Q(3*q*q,r*(3*q*q-5*r*r))
def V(q,r):return Q(1,r)+Q(3*r,q*q)
def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i==0:yield i;yield n//i
def periods(m,allowed,extra=65):
    ok=set(range(2*m-1,extra+1))
    prod={1}
    for i in range(1,m+1):
        prod={a*b for a in prod for b in allowed}
        if i>=4:
            for t in prod:
                for n in (t-1,t+1):ok.update(d for d in divisors(n)if d>=66)
    print('Candidate periods, largest',m,allowed,len(ok),max(ok))
    return len(ok)
for m,z,b,rr in [(3,1,7,994),(4,2,17,852),(5,2,33,977),(6,3,730,885),(7,3,2188,996)]:
    v=sum(U(b+1,r) for r in range(z+1,z+m))
    assert v<Q(rr,1000)and z**m+1<=b
    print('Row cutoff',m,b,v)
for m in range(6,8):
    q=2**m-1
    seen=set()
    for i in range(m):
        a=2**(m-1-i)
        t=1-2**i
        family={j*q//a for j in range(a)}
        possible=[r for r in range(q)if all((x+r)%q not in seen for x in family)]
        if i:assert possible==[t%q]
        seen.update((x+t)%q for x in family)
    assert len(seen)==q
    print('Binary period and covered positions',q,len(seen))

# Independently recover shifts by assigning each floor support to the
# unused residues. A digit vector is represented by its residue mask.
for m in (6,7):
    q=(1<<m)-1
    masks=[]
    for i in range(m):
        a=1<<i
        positions=[x for x in range(q) if (-a*x)%q<a]
        masks.append([sum(1<<((x+t)%q) for x in positions)for t in range(q)])
    def fill(i,used):
        if i<0:return int(used==(1<<q)-1)
        return sum(fill(i-1,used|mask)for mask in masks[i]if not (mask&used))
    assert fill(m-2,masks[m-1][0])==1
    print('Unique normalized shift assignment',q)
