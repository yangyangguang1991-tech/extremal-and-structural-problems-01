"""Independent check of the six successor tables using geometric sums.

The only input is code/178-cover.json. Run with standard Python 3.10 or later.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,isqrt
import json
D=960000000
Z=1000*D
tables=json.loads((Path(__file__).resolve().parent/'code'/'178-cover.json').read_text('utf-8-sig'))
rows=[(3,6,2,3,1265),(2,6,5,6,1327),(1,6,1,1,1322),(3,6,67,192,698),(2,6,33,64,816),(2,10000,1,1,5448)]
assert len(tables)==len(rows)
def reserved(L,H,a,b):
    # Intersect a line segment with translates of either signed target interval.
    for r in range(4,257):
        if r%3 and any((r*L-v+D-1)//D <= (r*H-u)//D for u,v in ((a,b),(-b,-a))):
            return F(1,r)
    return F(1,257)

def geom(d,m,z,cap,p):
    # Largest feasible exponent, then evaluate both geometric sums at once.
    if z==0:return F(2,d*m)
    limit=min(cap//z,isqrt((Z-1)//(p*d*z)))//m
    if limit<1:return 0
    t=1<<limit.bit_length()
    return F(2*(t-1),t*d*m)-F(p*z*m*(t-1),Z)

count=0
for i,(data,(K,start,a,b,length)) in enumerate(zip(tables,rows)):
    assert len(data['cs'])==length
    M=D*a//b
    L=D//start
    end=D//6 if i==5 else M if i==3 else D//2
    best=0
    for H,p,R in data['cs']:
        assert all(type(t) is int for t in (H,p,R))
        assert L<H<=end and 0<p and 4<=R<=32768
        cap=min(D//(2 if i==5 else 6),M-L)
        cost=F(p*(M-L),Z)
        if i<=2:cost+=sum(F(1,t) for t in [17,19][:K-1])
        elif i==5:cost+=geom(1,4,L,D//2,p)+geom(1,5,L,D//2,p)
        else:
            cost+=reserved(L,H,31*D//64,D//2)
            if K==3:cost+=reserved(L,H,D//6,33*D//64-L)
        for d in range(2,R+1):
            if d%3==0:continue
            bound=min(cap,(Z-1)//(d*p))
            first=max(1,(d*L-bound+D-1)//D)
            last=(d*H+bound)//D
            for u in range(first,last+1):
                if gcd(u,d)!=1:continue
                z=max(d*L-D*u,D*u-d*H,0)
                for m in ([2 if d==2 else 1,5,7][:K]):
                    cost+=geom(d,m,z,cap,p)
        # Use the actual harmonic majorant for K columns.
        f=sum(F(2,m) for m in [1,5,7][:K])
        cost+=2*(f+F(5000,p))/max(R+1,F(D,H)-F(2000,p))
        assert 0<=cost<F(985,1000),(i,L,H,p,R,cost)
        best=max(best,cost)
        L=H
        count+=1
    assert L==end
    print("Table",i+1,"cells",length,"upper bound in billionths",-(-best*10**9//1))
print("Total",count)