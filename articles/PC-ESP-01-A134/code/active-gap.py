"""Rational upper bounds in the explicit active-normal test."""
from fractions import Fraction as Q

def root_upper(x,k):
    if not x:
        return Q(0)
    a=1
    while Q(2)**(k*a)<x:
        a+=1
    while Q(2)**(k*(a-1))>=x:
        a-=1
    return Q(2)**a

def check(n,ell):
    # epsilon = 2^(-n*ell), t = 2^(-ell). Use the integral for n>2.
    t=Q(1,2**ell)
    R=(1+t)/(1-t)
    # epsilon times I_n <= n*t^2/(n-2)
    sigma=4*t+4*root_upper(Q(n,n-2)*t*t,2)
    if sigma>=1:
        return False
    delta=(R-1)/(n+1)
    N2=(n+1)*(n+2)
    a=10*N2*(n+3)*delta
    d1=2**(n+2)*root_upper(8*delta+2*a/N2,2)
    d2=2*(1+a+root_upper(2*6**n*delta,n+1)-(1-sigma)/R)/(1-sigma)
    return 2*(1-1/R)+max(d1,d2)<1/R

for n in range(3,13):
    ell=next(j for j in range(2,20*n) if check(n,j))
    print(n,"lower bound multiplier 1 + 2^(-%d)"%(ell*n))
