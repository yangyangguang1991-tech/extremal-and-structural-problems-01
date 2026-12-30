"""Rational comparisons used for the dimension-free rate."""
from fractions import Fraction as Q
s,w,t=Q(99,100),Q(21,100),Q(1,5)
assert 14*s**4-28*w*w>12
assert 8*s**7-56*w**3-168*w**5-1344*w**6>6
assert (14+112*t*t)/3==Q(616,100)
assert 56*32<67*27 and 67**2<4*1123
assert 14*256<45*81 and 1123*t*t+45<=90
assert Q(716,100)*6*4*t**4+4<Q(11,2)
assert (1+23*t**7)**6<2
assert 128*(2+2*Q(141422,100000))+64<683
assert Q(141422,100000)**2>2
for x in (129,512):
    assert 128*x+32<x*x
    e=Q(1,x*x)
    assert (1-e/2)**8>Q(1,8)
    print(x,"absorption factor at unit excess",Q(128*x+32,x*x))
