"""Rational checks for a peak criterion on the boundary logarithm."""
from fractions import Fraction as Q
from math import factorial

def enclose(t,m=20):
    assert 0<=t<m+2
    a=sum(t**k/factorial(k)for k in range(m+1))
    return a,a+t**(m+1)/factorial(m+1)/(1-t/(m+2))

def bounds(n,t):
    a,b=enclose(t)
    c,d=enclose(t/n)
    return tuple(2*n*(z-1-n*(w-1))/((n-1)*t**2) for z,w in [(a,d),(b,c)])

def main():
    x=Q(131455,100000)
    assert enclose(x/2)[1]-1>0
    assert (enclose(x/2)[1]-1)**2<x*x/2
    assert bounds(2,x)[1]<2
    assert bounds(2,x+Q(1,10**7))[0]>2
    for n in [2,3,4,5,6,10,25,100,1000]:
        a,b=0,2000000
        while a+1<b:
            j=(a+b)//2
            l,u=bounds(n,Q(j,10**6))
            if u<2:a=j
            elif l>2:b=j
            else:raise ArithmeticError("Increase the order")
        assert bounds(n,Q(a,10**6))[1]<2<bounds(n,Q(b,10**6))[0]
        print("Dimension",n,"bracket in millionths",a,b)
if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions")
    main()
