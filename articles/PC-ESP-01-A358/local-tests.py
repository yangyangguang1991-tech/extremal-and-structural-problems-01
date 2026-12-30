"""Direct integer envelope check for the even-modulus theorem.
Place intervals.json beside this script. The certificate producer is not imported.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,isqrt,prod,lcm
import json
if not __debug__: raise RuntimeError('Enable assertions.')
S=10**17
D=10**8
def up(a,b):return -(-a//b)
def bound(q):return up(S*q.numerator,q.denominator)
def primes(N):
    return [n for n in range(3,N+1,2)if all(n%p for p in range(3,isqrt(n)+1,2))]
def product(P):return prod((F(n,n-1)for n in primes(P)),start=F(1))
assert product(50000)<F('9.7')
assert F('.15')+F('9.7')*1024/50000+2*(256+F('4.4')/F('.15'))/1011<F('.93')
odds=list(range(1,13,2))
num=lcm(100,*odds)
rest=sum(num//m for m in odds)
X=100*D
def scan(row,triples):
    P,k,f,nextcap=row
    ps=primes(P)
    mul=product(P)
    rough=[]
    i=1
    while len(rough)<k:
        i+=2
        if all(i%p for p in ps):rough.append(i)
    assert mul*(1+sum(F(1,v) for v in rough[:-1]))<=F(nextcap,100)
    short=bound(mul*sum(F(1,v) for v in rough))
    def kernel(x):
        for p in ps:
            while x%p==0:x//=p
        return x
    labels=[r for r in range(3,1001,2) if kernel(r) in rough]
    weights=[(m,num//m)for m in odds]+[(13,f*(num//100)-rest)]
    assert weights[-1][1]>0
    worst=(0,)
    L=0
    for H,w,R in triples:
        assert all(type(a)==int for a in (H,w,R)) and L<H<=D and 2<=w<=150 and 5<=R<=32768
        cost=up(S*w*(D-L),X)+up(2*(f*w+42800)*S,100*w*(R+1))
        if L<5000:
            cost+=short
        else:
            assert w*1001**2*L>X
            for r in labels:
                if 2*r*L>D or w*r*r*L>=X:break
                cost+=up(S*(X-w*r*r*L),X*r)
        for d in range(5,R+1,2):
            # Positive gain requires distance strictly below X/(w*d).
            radius=min(D//2,(X-1)//(w*d))
            a=max(1,up(d*L-radius,D))
            b=(d*H+radius)//D
            if a>b:continue
            for h in range(a,b+1):
                if gcd(h,d)!=1:continue
                z=max(0,h*D-d*H,d*L-h*D)
                gain=0
                for m,t in weights:
                    diff=X-w*d*z*m*m
                    if diff<=0 or 2*m*z>D:break
                    gain+=t*diff
                cost+=up(S*gain,d*X*num)
        assert cost*100<(94 if P==1 else 93)*S
        worst=max(worst,(cost,L,H,w,R))
        L=H
    assert L*(k+1)>=D
    print('P',P,'cells',len(triples),'upper in units of 1e-17 and cell',*worst)
parts=json.loads(Path(__file__).with_name('intervals.json').read_text('ascii'))
assert list(map(len,parts))==[1118,1070,1342,2659,8764]
for stage,part in zip([(41,20,1000,431),(13,10,431,344),(7,7,344,297),(3,5,297,227),(1,3,227,159)],parts):
    scan(stage,part)
for i in range(12):
    q=4096*2**i
    loc=[sum(d*3**j<q for j in range(64)) for d in [1,5,7,11,13]]
    assert sum(loc)<=33+5*i and 125*(32+5*i)<q
print('All 14953 intervals passed.')
