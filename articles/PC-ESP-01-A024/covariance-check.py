"""Rational comparisons used in the covariance argument. Use Python 3.10+."""
from fractions import Fraction as Q
from math import factorial
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions.")
@lru_cache(None)
def lo(v):
    v=Q(v)
    assert 0<=v<=11
    return sum(v**i/factorial(i) for i in range(43))
def hi(v):
    v=Q(v)
    return lo(v)+2*v**43/factorial(43)
def ln(v):
    v=Q(v)
    assert 1<=v<=7
    x=(v-1)/(v+1)
    return 2*sum(x**(2*i+1)/(2*i+1) for i in range(30))
def D(h):
    b=Q(3,40)*(h+h*h/2)-(h**3/6+h**4/24)/120
    assert b>0
    return Q(3,40)-b/(lo(h)-1)
one=Q(1)
p=Q("1.98")
t=Q(1,49)
s=1+t
e=Q(".02")
a=Q(".37")
assert Q(".423")+Q(".86")*e<Q(".441")
assert 1+e*Q(".441")<Q("1.009")
assert Q(".86")-(Q(".422")/Q("1.009"))**2<Q(".69")
assert Q(".441")+Q(".009")<Q(".46")
assert Q(".874")**46*13<Q(".926")**47
assert Q("3.14")**3*2*Q(".13")**2>1
assert lo("1.84")>2*Q("3.14160")
assert 1+4*Q(".13")*(Q("1.84")**2+4*Q("1.84")+8)<13
assert 1+Q(".423")*2*e+Q(".926")*(2*e)**2/2<Q("1.02")
assert Q(".068")/(Q("3.14")*a)<Q(".059")
assert Q("3.14")**2>Q("1.8")**2*3
assert lo("1.09")>Q("2.96")
assert 1/lo(2*a)<Q(".48")
vmax=0
for j in range(370,900,5):
    h=Q(4*j,1000)
    r=1/lo(h/2)
    low=Q(".577")+ln(h)+1/(1+h)
    rr=1/hi(h+Q(".02"))
    square=((1+r*r)*Q(".823")+2*r*Q(".059"))/(1-r*r)
    assert square<Q("1.5")**2
    var=square+r*r/(2*(1-r*r))-(rr*low/(1-rr))**2-rr*low
    vmax=max(var,vmax)
assert vmax<Q("1.1"), float(vmax)
assert hi(Q("2.6")*t)*Q("1.1")<Q("1.17")
assert D(4*a)-(Q("1.17")+Q(".69"))*t/2>Q(".0008")
assert hi(Q("2.6")*t)*Q("1.432")**2<Q("2.17")
assert D(Q(2))-(Q("2.17")+Q(".69"))*t/2>Q(".0008")
cmin=1
for j in range(0,370,5):
    h=Q(j+5,1000)
    x=Q(j,1000)
    cmin=min(cmin,(1+2*x*x/3)*D(4*h)/(h*h))
assert cmin>Q(".158"),float(cmin)
assert hi(s*Q(".8")**2/6)<Q("1.12")
assert Q("1.12")*(4*(one/6-1/(3*(2+t)))+16*a*a/90)<Q(".04")
assert (one/3-Q(".8")**2/15)/s**3>Q(".26")
assert (Q(".922")*2/3-Q(".04")+Q(".158"))>Q(".73")
assert hi(Q(".027")*t)*(1+t/2+t)*Q(".027")**2*Q(".70")<Q(".001")
assert 1+t/2+t<Q("1.031")
assert Q(".69")*Q(".76")+2*Q(".46")*Q(".04")-Q(".99")*Q(".26")+Q("1.031")*Q("2.606")+Q(".001")-Q(".73")<Q("2.30")
assert Q("3.14")**99>1/Q(".12")**50
assert Q("1.009")*(2+one/Q(".88"))<Q("3.2")
rho=one/2-e/p
assert Q("3.2")/p**2/lo(10*p*rho)*(2/rho**2+2*e/p/rho**3)<Q(".021")**2
assert 10*hi(".2")<Q("12.3") and hi(e*Q(".42"))<Q("1.009")
assert Q(".926")-Q(".84")*Q(".422")+Q(".42")**2*Q("1.02")<Q(".867")**2
assert (Q(".888")*Q("1.009"))**2<Q(".93")**2*(1-(Q("12.3")*Q("1.009")*e)**2)
assert hi(t*(Q("1.027")/5)**2/2)<Q("1.001")
assert ((1+t/2)*Q("1.001")*Q(".82"))**4*Q(".776")**3<Q(".687")**4
assert lo(".216")>Q("1.24") and (3+t+Q(".432"))*hi(t*Q(".216"))<Q("3.5")
assert Q(".137")**2>Q(".93")*e
assert Q(".158")-Q("1.15")*t-Q(".687")*Q(".137")-Q("1.954")*Q(".93")*e>Q(".003")
print("Variance upper bound in millionths",int(10**6*vmax)+1)
print("Derivative lower bound in millionths",int(10**6*cmin))
print("All covariance and correction comparisons passed.")
