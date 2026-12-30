"""Exact rational and integer tests for odd moduli divisible by fifteen."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd, isqrt, lcm, prod
import json
if not __debug__:raise RuntimeError('Run with assertions enabled')
S=10**22
D=10**9
Z=1000*D
def ceil(a,b):return -(-a//b)
def upper(x):return ceil(x.numerator*S,x.denominator)
def primes(n):
    a=bytearray([1])*(n+1)
    for t in range(2,isqrt(n)+1):
        if a[t]:a[t*t::t]=bytes((n-t*t)//t+1)
    return [t for t in range(2,n+1) if a[t]]
ks=primes(1000000)
for P,K,f,g,mod,limit in [(1000000,5000,512,26,1,586136),(16000,300,26,18,1,887602),(10500,225,18,17,1,952472),(16000,300,26,11,15,736585)]:
    e=S
    for h in ks:
        if h>P:break
        if mod%h:e=ceil(e*h,h-1)
    assert Q(1,4)+Q(2*(f+20),K-7)+Q(e*K,S*P)<Q(limit,10**6)
    assert e*(P+K)<S*g*P
assert Q(1,2)+Q(2,7)+Q(1,10)+2*(Q(247,100)+50)/(Q(10000,9)-20)<Q(982,1000)
assert Q(1,2)+Q(2,7)+Q(2,11)<Q(982,1000)
def run(i,group,triple):
    P,K,f,g,cells,top=triple
    rows=group['cs']
    assert len(rows)==cells
    last=i==4
    start=900000 if last else 0
    ps=[p for p in ks if p<=P and 15%p]
    E=prod((Q(p,p-1)for p in ps),start=Q(1))
    rough=[]
    h=1
    while len(rough)<K:
        h+=1
        if gcd(h,15)==1 and all(h%p for p in ps):rough.append(h)
    if not last:assert E*(1+sum(Q(1,z)for z in rough[:-1]))<=Q(g,100)
    budget=upper(E*sum(Q(1,z) for z in rough))
    def part(r):
        for p in ps:
            while r%p==0:r//=p
        return r
    balance=Q(f,100)
    weights=[]
    for m in range(1,67):
        if gcd(m,15)!=1:continue
        b=min(balance,Q(1,m)) if m<64 else balance
        weights.append((m,b))
        balance-=b
        if balance==0:break
    assert not balance
    den=lcm(*(q.denominator for m,q in weights))
    wm=[(m,int(t*den))for m,t in weights]
    worst=(0,)
    for line in rows:
        hi,p,R=line
        assert all(type(z)==int for z in line) and start<hi<=D and 0<p<=3000 and 5<=R<=32768
        cost=ceil(S*p*(D-start),Z)
        if start==0:cost+=budget
        else:
            upper_r=min(D//(2*start),isqrt((Z-1)//(p*start)))
            pool=([1,7,11] if hi>20000000 else [1,7]) if last else rough
            for r in range(3 if last else 2,upper_r+1):
                if gcd(r,15)==1 and part(r) in pool:
                    cost+=ceil(S*(Z-p*r*r*start),r*Z)
        for d in range(2 if last else K+1,R+1):
            if gcd(d,15)>1:continue
            radius=min(D//2,(Z-1)//(p*d))
            a=max(1,ceil(d*start-radius,D))
            b=(d*hi+radius)//D
            if a>b:continue
            for h in range(a,b+1):
                if gcd(d,h)>1:continue
                dist=max(0,h*D-d*hi,d*start-h*D)
                if not last:
                    gain=0
                    for m,c in wm:
                        u=Z-p*d*m*m*dist
                        if u<=0 or 2*m*dist>D:break
                        gain+=u*c
                    cost+=ceil(gain*S,d*den*Z)
                else:
                    for x in ((2,7,11)if d==2 else(1,7,11)):
                        if not dist:
                            cost+=ceil(2*S,d*x)
                            continue
                        cap=min(D//(2*dist),isqrt((Z-1)//(p*d*dist)))
                        if x>cap:continue
                        count=(cap//x).bit_length()
                        # Exact sums of both geometric progressions.
                        c=2**count
                        cost+=ceil(S*(c-1)*(2*Z-p*d*dist*x*x*c),d*x*c*Z)
        tail=2*(Q(f,100)+Q(5000,p))/max(Q(R+1),Q(D,hi)-Q(2000,p))
        cost+=upper(tail)
        assert cost*10**6<S*top,(i,start,hi,cost)
        worst=max(worst,(cost,start,hi,p,R))
        start=hi
    assert start*(2 if last else K+1)>=D
    print('Stage',i+1,'intervals',cells,'upper in 1e-22 units and cell',*worst,flush=True)
source=Path(__file__).with_name('code')/'176-fifteen.json'
groups=json.loads(source.read_bytes())
assert len(groups)==5
for i,t in enumerate([(43,16,1100,470,383,971534),(19,7,470,370,651,947362),(2,4,370,263,1051,971776),(2,3,263,247,3283,971985),(2,3,247,0,3338,981998)]):
    run(i,groups[i],t)
