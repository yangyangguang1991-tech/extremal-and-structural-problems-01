"""Independent rational checks. Use Python 3.10 or later with assertions enabled."""
from fractions import Fraction as F
from math import gcd

def H(t):
    return sum(F(1,j) for j in range(1,t+1))
low,high=F(31415926,10**7),F(31415927,10**7)
# Machin's identity with the arctangent alternating-series error.
def atan(d,k): return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(k))
assert low<16*atan(5,10)-4*atan(239,11)<16*atan(5,11)-4*atan(239,10)<high
assert high**2/6<F(329,200) and low**4/120-high**6/20160>F(19,25)
a,b,g=F(329,200),F(19,25),F(7,3)
assert b-a*g+b*g/2<0 and g-a+(b-a*g)/4+b*g/16>0

cap=468
assert 3*cap<2**11 and 20**2<cap
assert (3*(6+F(7,12)))**2<cap
q=4*cap
assert 2**11>q and 11**2*9<q
assert F(4*q,q-2)+4<F(801,100)
d=F(7245,1000)
assert (d*F(2,3)-F(7,12))**2>18
b=F(1001,100)+d*d/3
assert F(524,100)**2<b<F(52447,10000)**2
assert b+F(1602,100)<F(660,100)**2
assert 3*(F(52447,10000)+d)**2<cap
assert (F(660,100)+d)/(F(524,100)+d)<F(10,9)
assert 7*F(100,81)<F(35,4)
print("Chain multiplier:",cap,"square completion shift:",d)
# Exhaustive small-row checks by enumerating increasing divisible chains.
count=0
for q in range(7,256):
    U=[x for x in range(1,(q+1)//2) if gcd(x,q)==1]
    for i,x in enumerate(U):
        r=pow(x,-1,q)
        best={}
        for y in U[:i]:
            z=min(r*y%q,-r*y%q)
            best[y]=F(q,x*z)+max((best[t] for t in best if y%t==0),default=0)
        assert max(best.values(),default=0)<4+F(4*q,q-2)
        count+=1
print("Maximum-chain checks:",count)
