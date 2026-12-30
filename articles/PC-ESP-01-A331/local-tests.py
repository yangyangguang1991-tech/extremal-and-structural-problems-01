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
for m in [8]:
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
assert sum(U(66,r)for r in range(5,12))<Q(95865,100000)
assert periods(8,(2,3,4))==309
for L,z,d in [(20000573,11999543,37),(20000161,4847807,129)]:
    assert all(L%a for a in range(2,isqrt(L)+1))
    assert pow(z,d,L)==1 and all(pow(z,t,L)!=1 for t in divisors(d)if t!=d)
    assert 4*L**2<2**53-1
    print('Field and exact order',L,d)
def upper(d,r):
    u=Q(333,106*d)**2
    v=Q(355*r,113*d)**2
    return (1-u/6+u*u/120)/(r*(1-v/6+v*v/120-v**3/5040))
for d,R in [(37,[18,15,12,3,14,6,9]),(129,[2**k for k in range(1,7)])]:
    s=sum(upper(d,r)for r in R)
    assert s<1
    print('Strict gap in billionths',d,int((1-s)*10**9))
