"""Rational endpoint checks for the sharpened hemisphere estimate."""
from fractions import Fraction as F
from math import isqrt

def log_upper(x):
    assert x>=1
    if x>2:
        return log_upper(x/2)+log_upper(F(2))
    y=(x-1)/(x+1)
    return 2*sum(y**j/j for j in range(1,48,2))+2*y**49/(49*(1-y*y))

for n,a,b,level,goal in [(3,420,42,452,5),(4,230,13,201,6)]:
    alpha,delta=F(a,1000),F(b,1000)
    assert 4*delta/(1-delta)<alpha**2 and 2*alpha**2<F(3,5)
    assert F(3,5)/(2-F(3,5))**2<F(1,2)
    assert delta<=F(1,20)
    C=log_upper(2/(1-alpha))/(1+alpha)
    lam=2*(n+1)
    P=1
    for j in range(2,n+2):
        P*=j
    scale=10**12
    root=isqrt((P*scale)**2//lam**n)
    assert (root+1)**2*lam**n>(P*scale)**2>=root**2*lam**n
    gain=F(n*(n+3),lam)*(F(root,scale)-1)*(1+F(1,n+1))
    assert 0<gain<1
    error=F(n,2)*C*(6-4*delta)*delta+F(n-1,2)*delta*log_upper((1+delta)/delta)
    error-=delta*((1-alpha)/4+gain)
    assert error<F(level-goal,1000)
    print(n,'correction below',int(error*10**6)+1,'millionths')
