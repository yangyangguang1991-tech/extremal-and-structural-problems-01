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
for m in range(6,10):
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
e0=[q for q in range(2,34)if gcd(q,15)>1 and q%15 and 15%q and sum(gcd(q,r)==1 for r in range(q))>=10]
assert e0==[21,25,27,33]
for q,bound in zip(e0,[813,952,779,758]):
    slots=[r for r in range(3,(q+1)//2)if gcd(q,r)==1][:4]
    assert sum(U(q,r)for r in slots)<Q(bound,1000)
    print('No double',q,slots)
assert sum(U(16,r)for r in (3,5,7))<Q(803,1000)
assert sum(V(2048,r)for r in range(4,9))+3*V(2048,31)<Q(982,1000)
assert 6*V(2048,67)+V(2048,2)+V(2048,3)<Q(924,1000)
assert sum(V(258,r)for r in range(5,12))+V(258,17)<Q(999,1000)
assert 8*V(258,15)<Q(54,100)
assert periods(9,(2,3))==190
assert periods(9,(2,3,4))==441
assert periods(9,(2,3,4),257)==563
# Rebuild seeds with backward stepping from the identity, using an inverse
# multiplier at every step. Ignore words with a repeated unsigned vertex.
from itertools import product
from math import prod
starts={(q,(1,)) for q in range(17,66)}
qset=set(range(17,258))
for n in range(4,10):
    for word in product((2,3,4),repeat=n):
        h=prod(word)
        for q in set(divisors(h-1))|set(divisors(h+1)):
            if q<66:continue
            pos=1
            nodes=set()
            for r in word:
                nodes.add(min(pos,q-pos))
                pos=pos*pow(r,-1,q)%q
            assert pos in (1,q-1)
            if len(nodes)==n:
                qset.add(q)
                starts.add((q,tuple(sorted(nodes))))
print('Periods including the short scan, cycle and singleton seeds',len(qset),len(starts))
assert len(qset)==563 and len(starts)==141122
# The denominator of U increases up to q/sqrt(5) and decreases thereafter.
# Minimize its rounded reciprocal by inspecting both neighbours of the peak.
from functools import lru_cache
@lru_cache(maxsize=262144)
def score(q,r):
    f=isqrt(q*q//5)
    t=max(x*(3*q*q-5*x*x)for x in (min(f,r),min(f+1,r)))
    return (300000*q*q+t-1)//t
def normalize(q,nodes):
    candidates=[]
    for x in nodes:
        u=pow(x,-1,q)
        row=tuple(sorted(min(u*t%q,-u*t%q) for t in nodes))
        candidates.append((sum(score(q,r)for r in row[1:]),x,row))
    return min(candidates)[2]
seeds={(q,normalize(q,t))for q,t in starts}
print('Deduplicated normalized seeds',len(seeds))
assert len(seeds)==16802
