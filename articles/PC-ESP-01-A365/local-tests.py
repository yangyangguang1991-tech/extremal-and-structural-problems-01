"""Independent rational checks of the initial reductions and analytic endpoints."""
from fractions import Fraction as Q
from math import gcd, isqrt
from functools import lru_cache
N=10**6
# Use Eratosthenes with products bracketed at scale 2^104.
flags=bytearray([1])*(N+1)
for i in range(2,isqrt(N)+1):
    if flags[i]:
        flags[i*i::i]=bytes((N-i*i)//i+1)
primes=[i for i in range(2,N+1) if flags[i]]
@lru_cache(None)
def product(P,s):
    b=t=1<<104
    for i in primes:
        if i>P:break
        if s%i:t=(t*i+i-2)//(i-1)
    return Q(t,b)
for s,p,k,f,r,n in [(1,N,5000,512,586136,26),(1,16000,300,26,887602,18),
                     (1,10500,225,18,952472,17),(15,16000,300,26,736585,11),
                     (3,16000,300,26,972000,12)]:
    e=product(p,s)
    bound=Q(1,4)+Q(2*(f+20),k-7)+k*e/p
    assert e*(1+Q(k,p))<n and bound<=Q(r,N)
    print("Initial product",s,p,"row ceiling in millionths",-(-bound*N//1))
def rank(P,K,s,post):
    parts=[1]
    u=1
    while len(parts)<K:
        u+=1
        if gcd(u,s)==1 and all(u%i for i in range(2,P+1)):parts.append(u)
    cost=product(P,s)*sum(Q(1,t) for t in parts)
    assert cost*100<=post
    print("Residuals",s,P,K,"ceiling in hundredths",-(-cost*100//1))
for p,k,f in [(113,26,670),(43,13,560),(19,8,478),(13,6,430),(7,5,374),(5,5,343),(2,4,287)]:rank(p,k,3,f)
for p,k,f in [(41,20,431),(13,10,344),(7,7,297),(3,5,227),(1,3,159)]:rank(p,k,2,f)
assert product(50000,2)<Q(97,10)
# Generate the proposed smooth progressions multiplicatively, without factor removal.
base=sorted({r*2**a*5**b*7**c for r in [1,11,13,17,19]
             for a in range(13) for b in range(6) for c in range(5)})
assert base[58]<min(2**13,5**6,7**5) and sum(base[:59])==4196
assert Q(19,5)*max(Q(59,4196),Q(58,4096))<Q(54,1000)
def tails(w):
    f=Q(187,50)
    return (2*(f+Q(25,8)/w)/(N-2/w)
            +Q(4,3)*(f+Q(214,100)*4/(3*w))/(N-Q(8,3)/w))
for price,extra,limit in [(Q(3,100),Q(1,6),950),(Q(1,5),Q(34,1000),987)]:
    cost=Q(3,4)+Q(2,1000)+extra+price+tails(price)
    assert cost*1000<limit
    print("Small-argument ceiling in millionths",-(-cost*N//1))
assert Q(19,5)**2*Q(4,15*N)<Q(2,1000)**2
for d in [5,7,11,13]:
    gain=Q(2,3*d)-Q(N-d,10*N)
    assert gain<(Q(34,1000) if d==5 else 0)
assert Q(2,3*17)<Q(1,20)
assert Q(1,4)+2*(Q(374,100)+20)/242<Q(447,1000)
assert 2*(Q(1,5)+Q(1,7)+Q(1,11))+Q(1,20)+2*(Q(287,100)+100)/3960<Q(97,100)
assert Q(94,100)+2*(Q(12,5)+125)/9950<Q(966,1000)
print("Analytic cutoffs passed")