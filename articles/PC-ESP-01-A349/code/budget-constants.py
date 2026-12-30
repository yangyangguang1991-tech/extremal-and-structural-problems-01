"""Rational comparisons for the reciprocal sine budget proof."""
from fractions import Fraction as F
T=F(967,1000)
c=F(101,100)
a=F(315,10000)
b=F(56,10000)
assert a*a>2*c/2048 and b*b>2*c/65536
assert 65-265*F(1,4)+150*F(1,16)>0
assert F(86,1000)+F(5,2)*a < F(165,1000)
assert F(924,1000)-F(5,2)*a > F(845,1000)
assert (F(15,1000)-F(4,2048))**2 > F(33,100)/2048
assert 13*F(98,100)/12>c
assert F(3*65536,2*65536-1)<F(1501,1000)
assert (F(122-86,1000)-F(8,2048))**2 > F(25,4)*F(33,100)/2048
assert (T-F(4,2048)-F(61,1000)-F(887,1000))**2>F(25,16)*F(33,100)/2048
assert F(2*2049,3*2047)<F(668,1000)
assert F(2,2043)<F(1,1000)
tests = {
    "small minimum":F(29,42)+F(4,700)+F(165+125,1000)*F(16,21)+F(5,4)*a,
    "large minimum":F(17,21)+F(4,700)+(F(86,1000)+F(75,4096))*F(16,21)+F(75,8192),
    "large divisor":F(5,6)+F(247,2000)/(2-c/3)+F(5,4)*F(15,1000),
    "nondyadic":F(67,100)+F(1501,1000)*(F(86,1000)+F(5,2)*b)+F(5,4)*b+F(23,180),
    "odd quotient":F(668+1+244,1000)+F(5,4)*a,
    "outside":F(3,4)+F(122,878)+F(5,4)*a,
}
for k, v in tests.items():
    assert v<T
    print(k, "upper in millionths", -(-v*10**6//1))
assert F(2,3)+F(4,71)<F(3,4)
assert 10*1000<33*33*33 and 10*1000<129**2
u=F(3,130)
assert 4000*(u-u**3/6)**2>1
assert F(271,100)**12>F(202,100)*65536
print("all exact comparisons verified")
