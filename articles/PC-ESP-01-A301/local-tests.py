"""Rational margins at the worst endpoint. Use 3.14 < pi < 22/7."""
from fractions import Fraction as F
from math import factorial
def exp_lo(u):
    return sum(u**k/factorial(k) for k in range(35))
def exp_hi(u):
    return exp_lo(u)+u**35/factorial(35)/(1-u/36)
x=F(256)
e=exp_hi(F(1))
pi=F(22,7)
assert exp_lo(F('5.55'))>x and F('5.55')/x<F('.022')
assert e**2*pi*(x+1)<x*x
assert F('1.77')**2<F('3.14') and F('1.41')**2<2 and F('5.66')**2>32
assert 2*F('1.022')<F('1.5')**2
assert 1+24+F('1.022')*x<F('1.13')*x
assert F('6.05')<8
assert pi*(x+1)/x*F('1.13')**2<exp_lo(F('1.5'))
assert e**3<32 and e**3*6 < 2**256
assert F('1.5')+F('1.022')*F('5.66')<F('7.4')
assert F('7.4')*F('5.66')<42
assert 3*e**2*(F(1,16)+F('7.4'))<F('1.77')*exp_lo(F('4.6'))
assert F('4.6')<x*F('.018')
assert 2*F('.982')-42*F('.018')>F(6,5)
assert 24+F('1.022')*x+2<F('1.41')*(x-F(1,2))
assert (6/x)**2<F(1,2) and 3*F('5.55')+F('10.5')<x/9 and x>27
assert (1-3/x)*F(171,200)*F(6,5)>1
assert F('.43')**2<1-F('.9')**2 and F('.9')*F('1.9')<4*F('.43')
assert F(1,6)+2/x<F('.175')
assert 1-9/(2*x)-3*F('.175')>0
print('A301. The endpoint bounds and the two sign tests pass at x = 256.')
