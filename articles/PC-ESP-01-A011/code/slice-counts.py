"""Small exact moment counts and rational exponent checks. Python 3.11."""
from collections import Counter
from itertools import combinations_with_replacement
from math import factorial, prod
from fractions import Fraction as F
import json

def require(test):
    if not test:
        raise ValueError("check failed")

def count(H,E):
    powers=[tuple(x**j for j in E) for x in range(H+1)]
    grouped={}
    diag=off=all_terms=0
    types=Counter()
    witness=None
    for x in combinations_with_replacement(range(1,H+1),6):
        mx=Counter(x)
        w=720//prod(factorial(v) for v in mx.values())
        key=tuple(map(sum,zip(*(powers[v] for v in x))))
        bucket=grouped.setdefault(key,[])
        diag+=w*w
        all_terms+=w
        for y,v in bucket:
            my=Counter(y)
            common=sum((mx & my).values())
            require(common<2)
            count=2*w*v
            off+=count
            n=len((mx-my)+(my-mx))
            types[common,n]+=count
            if n==12 and witness is None:
                witness=[y,x]
        bucket.append((x,w))
    require(all_terms==H**6)
    require(sum(sum(w for _,w in g)**2 for g in grouped.values())==diag+off)
    return dict(height=H,powers=E,diagonal=diag,other=off,
                classes=[list(k)+[v] for k,v in sorted(types.items())],
                distinct=witness)

def exponents():
    a,b,u,v=map(lambda k:F(k,10**6),[451802,346681,894428,1154701])
    A=F(451801,10**6)
    require(24*A**4<1<24*a**4 and 24*b**3>1)
    require(5*u**2>4 and 3*v**2>4)
    require(2*b<u and b+F(1,4)<u and b+F(1,2)<v)
    require(2*a+u<4*A and 3*a+F(1,4)<4*A and b+v<4*A)
    require(3*2*A>4*b)
    lower=F(346680,10**6)
    require(24*lower**3<1 and 4*a<F(3,2)+lower)
    require(4*a<F(180721,100000))
    print("Exponent bounds verified")

if __name__=="__main__":
    exponents()
    for H,E in [(20,(1,2,3,4)),(13,(1,2,3,5)),(13,(2,3,4,5))]:
        print(json.dumps(count(H,E),sort_keys=True))
