"""Exact scalar checks for the quartic ratio and the logarithmic interval."""
from fractions import Fraction as F
from math import factorial
import json

# Evaluate the rational change of parameter at six distinct points.
# Both sides have degree at most five after clearing the denominator.
columns = [[4128059232,10318976800,8667046080,2481717260,36009820,5667947],
           [5667947,2261446,27631138436,28646942632,16387144224,4128059232]]
for (a,b),coef in zip(((0,5),(5,22)),columns):
    assert min(coef)>0
    for t0 in range(6):
        d=22*(1+t0)
        t=F(a+b*t0,d)
        p=89*(3-2*t+2*t*t)**2-t*(1-t)**2*(88-89*t)**2
        assert d**5*p==sum(c*t0**i for i,c in enumerate(coef))
l=F(4001,4000)
def odd(t):
    return F(2,3)*F(71,63)*t**3+F(19,7)*t**5/15/(1-F(2,21)*t**2)
assert odd(1)==1-F(46,945)
assert odd(l)<F(953,1000)
e=sum(F(1,factorial(j)) for j in range(7))+F(8,7*factorial(7))
upper=F(273,100)
assert e<F(272,100) and e*4000/3999<upper and upper**4<89
cosh_upper=1/(1-F(1,200))
sinh_ratio_upper=1/(1-F(1,600))
assert (1+F(1,200))/sinh_ratio_upper>l
assert 2*cosh_upper<F(202,100)
x=F(1,32)
assert 4*x*(1-x)*(1-2*x)**2>F(1,16)
assert 4*(1-x)*(1-2*x)**2>3
tail=F(4*7*8,14*3)
assert tail==F(16,3) and 2+4*tail<30 and 2*(16-1)==30
error=F(202,100)*upper*30*(l-1)
gap=1-error-odd(l)
assert error<F(42,1000) and gap>F(1,200)
# A strictly increasing product-ratio extension over exp(2).
def bounds(x):
    n=18
    partial=sum(x**k/factorial(k) for k in range(n+1))
    return partial,partial+x**(n+1)/factorial(n+1)/(1-x/(n+2))
old=bounds(F(2))[1]
new=bounds(2*l)[0]
ratio=F(7391,1000)
assert old<ratio<new
print(json.dumps(dict(columns=2,points=12,threshold=str(l),odd_bound=str(odd(l)),
    error_bound=str(error),remaining=str(gap),example_product_ratio=str(ratio))))
