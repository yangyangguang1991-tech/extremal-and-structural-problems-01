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

def H(t):
    return sum(F(1,j) for j in range(1,t+1))
low,high=F(31415926,10**7),F(31415927,10**7)
# Machin's identity with the arctangent alternating-series error.
def atan(d,k): return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(k))
assert low<16*atan(5,10)-4*atan(239,11)<16*atan(5,11)-4*atan(239,10)<high
assert high**2/6<F(329,200) and low**4/120-high**6/20160>F(19,25)
a,b,g=F(329,200),F(19,25),F(7,3)
assert b-a*g+b*g/2<0 and g-a+(b-a*g)/4+b*g/16>0
B=2*H(207)+2*(H(344)-H(254))+F(512,511)*F(24,256)*9
saving=2-F(12,11)+F(2,3)-F(12,23)
assert B<F(13276,1000) and saving>1
c,h,E=F(7,6),F(14,9),F(19)
assert B-saving+4+c+h<E and 12<E-4-h
assert 3*h>=4*c and h>c
r=F(1587,1000)
assert r**3<4 and r*r>F(5,2) and F(8,5)**3>4
assert (F(8,5)**2+1)<4 and 2*r>3
N=2*E-4-h+c
P=3*E-4-2*h+2*c
Q=max(F(5,2)*N,P+E,4*E,E+3*(E-4-h)+E-h+3*c)
assert N<34 and P<34*r and Q<34*r**2 and E*F(8,5)<34
assert 2*(F(37,2)+F(400,127))*15<34*24
assert F(11,10)*F(17,15)<F(3,2)
assert (4*H(19)+15)*4096<126976
print("Sine error",c,"margin",h,"terminal bounds",N,P,Q)
print("Uniform growth multiplier 34 verified for the stated recurrence.")
