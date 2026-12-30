"""Check arithmetic at the effective threshold."""
from math import comb
from fractions import Fraction as F
def check(test):
    if not test:
        raise ArithmeticError("comparison failed")
def tri(n):
    return n*(n+1)//2
for q in range(3, 10003):
    for p in (2000*q**3, 2000*q**3+8*q-1):
        h=p//(8*q)
        t=tri(p)
        M=q*t+comb(q,2)
        check(M>q*(p+2)+q**2 and q*(p+2)+q**2<=2*q*p)
        check(9*q*h>=p and 8*q*h<=p)
        check(h*p>40*q*q*p and (q-1)*tri(h)>5*q*q*p)
        check((4*q-5)*p-4*q+4>5*p)
        check(t+3*p*q*q<M and t>3*p*q*q)
        check((q-1)*(t+p)+2*q*p<M and 2*q*p<t)
        check((t//3)-q*(p+2)>F(p,2)+6)
        check(2*q*tri(q)<p and q+2*q*comb(q,2)+1<p)
        if q%2==0:
            check(4*t-4+(q-1)**2<=M and 2*p*p+q*q-3<=M)
print("20000 arithmetic samples passed")
