"""Strict scalar tests for the first-variance estimate."""
from fractions import Fraction as Q
def verify(b):
    if not b:raise ArithmeticError
a=Q(2,3)
for m,t,ceiling in zip(range(2,9),(2,Q(3,2),Q(5,4),1,1,1,Q(1,2)),(926,903,870,953,831,732,691)):
    n=m+1
    verify((a*((m-1)*t+n)/m)**m<=n)
    r=(a*(n-t)/m)**m
    if m in (3,4):
        K=sum((a-1+Q(j,m))*a**(j-2) for j in range(3,m+1))+a-1
        verify(K>=0)
        v=a*a*(1+K+Q(1,m-1))+r+Q(m-1,4)*r*r
    else:
        v=max(a*a,a**(m+1)+sum(j*a**j for j in range(2,m+1))/m)+(1+a)*r
    verify(ceiling-1<1000*v<=ceiling<1000)
    print("Degree",n,"upper bound",v,"ceiling",ceiling)
