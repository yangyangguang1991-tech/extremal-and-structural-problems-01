"""Exact rational estimates for small scaled heights."""
from fractions import Fraction as Q
from math import factorial
def check(t):
    if not t:raise ArithmeticError()
p=Q(1,8)
M=Q(117,100)
R=Q(4,5)
check(Q(2,5)*Q(8,7)**8<M)
for Y in [Q(15,10000),Q(18,10000)]:
    u=Y/R
    check(1/M-Y>R)
    check((R+Y)/(R-Y)<Q(101,100))
    def der(j):return Q(21,10)/R**j*(j-(j-1)*u)/(1-u)**2
    check(der(2)<7 and der(3)<13)
    check(Q(21,10)/R/(1-Q(1,5)/R)**2<Q(47,10))
    check(sum(Q(33,10)**j/factorial(j) for j in range(11))>26)
    check(Q(4,10)*Q(47,10)+Q(33,10)<Q(11,10)*5)
    e=M*M*Y*Y
    cost=p*M*M*(p/(1+p)+e/(1-2*e))
    check(cost<Q(191,10000))
    tail=Q(21,10)/R**4/(1-u**2)
    check(tail<6)
    upper=Q(1,8)+Q(21,2)*Y+Q(191,10000)+6*Y**2
    check(upper<Q(1,6)-Y**2/72 and (Y>Q(15,10000) or upper<Q(161,1000)))
    print("Scaled height",Y,"ceiling per million", -(-10**6*upper//1))
