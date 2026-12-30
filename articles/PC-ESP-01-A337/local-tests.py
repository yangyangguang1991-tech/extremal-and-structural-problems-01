"""Stand-alone exact checks. Invoke with Python 3.10 or later."""
from fractions import Fraction as F
from math import gcd, lcm
from collections import Counter

def V(d,r):
    return F(1,r)+F(3*r,d*d)
for d,terms,upper in [(576,[*range(5,12),33,33],999),(576,[17]*8+[2],972),
                      (4096,[*range(4,9),36,36,36,36],996),
                      (4096,[116]*6+[3,4,5],836),(4096,[57]*7+[2,3],957)]:
    assert sum(V(d,r) for r in terms)<F(upper,1000)
print("All five missing-label bounds are strict.")
for n,total,two in [(16,2048,0),(17,7710,8),(18,7776,4),(19,27594,9),(20,24000,2)]:
    q=(1<<n)-1
    counts=Counter(u.bit_count() for u in range(1,q) if gcd(q,u)==1)
    assert all(c%n==0 and c==counts[n-j] for j,c in counts.items())
    assert sum(counts.values())==n*total and counts[2]==n*two
    if n==16: assert [counts[j]//n for j in range(1,n)]==[1,0,21,54,162,202,392,384,392,202,162,54,21,0,1]
    print("Binary",n,total,two)
def necklace(n):
    return sum(sum(2**gcd(i,k)-1 for i in range(k))//k for k in range(2,n+1))
assert lcm(*range(1,19))==12252240
assert [necklace(k) for k in (18,20)]==[31218,111300]
print("Necklaces",necklace(18),necklace(20))

def anchored(q):
    # Enumerate unsigned sets in ordinary increasing order. Keep the
    # unique subset masks in a table truncated at multiplicity two.
    M=10**7
    u=[x for x in range(1,(q+1)//2) if gcd(x,q)==1]
    def least(x):
        return min(x%q,-x%q)
    cap=2*M
    w={}
    for r in u:
        den=r*(39*q**4-65*r*r*q*q+30*r**4)
        cap=min(cap,-(-39*M*q**4//den))
        w[r]=cap
    val={(x,y):w[least(y*pow(x,-1,q))] for x in u for y in u}
    def visit(R,next_i,S):
        if len(R)>=3 and all(sum(val[x,y] for y in R if y!=x)>=M for x in R):
            for H in S.values():
                if H<0: continue
                A=[(-a if H>>j&1 else a)%q for j,a in enumerate(R)]
                yield min(tuple(sorted(y*pow(x,-1,q)%q for y in A)) for x in A)
        if len(R)==16: return
        for i in range(next_i,len(u)):
            v=u[i]
            # A newly completed orbit must contain the last addition.
            if q%2:
                a=least(2*v)
                while a in R: a=least(2*a)
                if a==v: continue
            if sum(w[x] for x in R[1:])+sum(w[x] for x in u[i:i+16-len(R)])<M:
                break
            T=S.copy()
            for y,h in S.items():
                k=(y+v)%q
                T[k]=-1 if k in S else h | (1<<len(R))
            if max(T.values())>=0: yield from visit(R+[v],i+1,T)
    return set(visit([1],1,{0:0,1:1}))

listed=[(23,(1,10,11,16,17,21),72),(23,(1,3,15,17,18,21),68),(25,(1,11,17,18,19,23),43)]
got={(q,A) for q in range(7,42) for A in anchored(q)}
# Lexicographic representatives in the source may use string ordering.
def canon(q,A):
    return min(tuple(sorted(y*pow(x,-1,q)%q for y in A)) for x in A)
assert got=={(q,canon(q,A)) for q,A,_ in listed},got
for q,A,k in listed:
    assert sum(pow(x,-1,q) for x in A)==k and k%(5 if q==25 else 23)
print("Signed direct survivors through 41",sorted(got))
