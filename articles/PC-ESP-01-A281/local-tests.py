"""Exact binomial-basis signs from the two original test gaps."""
from fractions import Fraction as F
from math import comb, prod

def real(d):
    U=F(d-1,d+2)
    V=F(4*(d-1)*(d-2),3*(d+2)*(d+4))
    scale=F(9*d*d*(d+2)**2*(d+4)**2,d-1)
    gap=scale*(d*V-(U+V/d)**2)
    assert gap==12*d**3*(d+2)*(d+4)*(d-2)-(d-1)*(3*d*(d+4)+4*(d-2))**2
    return gap

def cr(d):
    M=F(2,d*(d+1))
    b=F(3,d*(d+5))
    W=F(24,prod(range(d,d+4)))*(b+F(1,2))**2
    T=W-M**2/2-2*M*b**2
    assert T==F(4*(d-1),d**2*(d+1)**2*(d+5))
    scale=40*d**6*(d+1)**2*(d+5)**4
    gap=scale*(3*T/5-M*W/4-W**2/32)
    X,Y=(d+2)*(d+3),d+5
    assert gap==96*(d-1)*d**4*Y**3-120*d**2*X*Y**2-45*X**2
    return gap

for f,start,D,c in ((real,3,6,2362),(cr,2,8,38448)):
    vals=[f(d) for d in range(start,start+D+2)]
    coeff=[]
    while vals:
        coeff.append(vals[0])
        vals=[b-a for a,b in zip(vals,vals[1:])]
    assert coeff[0]==c and coeff[-1]==0 and all(v.denominator==1 and v>=0 for v in coeff)
    power=[F(0)]*(D+1)
    term=[F(1)]+[F(0)]*D
    for j,y in enumerate(coeff[:-1]):
        power=[u+v*y for u,v in zip(power,term)]
        term=[((term[i-1] if i else 0)-j*term[i])/(j+1) for i in range(D+1)]
    assert all(a.denominator==1 and a>=0 for a in power)
    print(f.__name__,list(map(int,coeff[:-1])),list(map(int,power)))
