from fractions import Fraction as F
from math import gcd
res=[]
for j in range(1,101):
    q=j
    while q%2==0:q//=2
    m=next(i for i in range(1,q+1) if (2**i-1)%q==0)
    d=m//gcd(m,j)
    phi=sum(gcd(i,d)==1 for i in range(1,d+1))
    allowed=[i for i in range(1,m+1) if gcd(i,m)==1]
    # Count hits on a complete period of powers starting beyond j.
    atom=2**j%j
    w=[atom]
    for i in range(m):w.append(w[-1]*atom%j)
    assert w[-1]==w[0]
    hit=[i for i in allowed if w[i-1]==atom]
    assert len(hit)*phi==len(allowed)
    res.append(F(1,j*phi))
print("profiles",len(res),"sum",sum(res))
print("first twenty"," ".join(map(str,res[:20])))
s=[1]*10001
for i in range(2,101):
    for k in range(i*i,10001,i):s[k]=0
x,y=0,1
hits=cnt=0
for i in range(10000):
    if i>=7 and s[i]:
        assert (y%i==0)==(i%5 in [2,3])
        cnt+=1
        hits+=int(y%i==0)
    x,y=y,x+y
assert (cnt,hits)==(1226,617)
print("Fibonacci",cnt,hits)
