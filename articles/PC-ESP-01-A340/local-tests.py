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

count=0
for k in range(3,51):
    q=4**k+1
    def fold(x):
        return min(x%q,(-x)%q)
    A={4**i for i in range(k)}
    B={fold(3*2**j) for j in range(2*k)}
    for h in range(3):
        X=A|B|{2*4**i for i in range(h)}
        assert len(X)==3*k+h and all(gcd(x,q)==1 for x in X)
        assert sum(fold(2*x) not in X for x in A)==k-h
        for x in X:
            u=pow(x,-1,q)
            # Round each lower bound down independently.
            Q=10**35
            assert sum(max(Q//fold(u*y),3*Q//q) for y in X if y!=x)>=Q
            count+=1
print("Construction rows checked using downward rounding:",count)
