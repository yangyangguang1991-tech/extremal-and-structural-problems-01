"""Ordinary-power expansion, beta moments and exact positivity."""
from fractions import Fraction as F
from math import prod,comb
from flint import fmpq_poly as Poly
x=Poly([0,1])
def rising(a,n):
    return prod(a+i for i in range(n)) if n>=0 else 1/prod(a-i for i in range(1,1-n))
def beta(f,k=0):
    return sum(F(str(c))*rising(F(5,2),i)*rising(F(13,6),k)/rising(F(14,3),i+k) for i,c in enumerate(f))
def row(y,S):
    a,d,l,u,v=map(F,S.split())
    P=sum(c*comb(4,i)*x**i*(1-x)**(4-i) for i,c in enumerate(y))
    Q=2*P-12*(1-x)*P.derivative()
    W=beta(P**4)
    B=beta(x*(P*Q)**2,-1)
    J=beta(x**2*Q**4,-2)
    T=sum(beta(x*P**4,j)*rising(F(1,5),j)/rising(1,j) for j in range(49))
    assert W>0 and F('1.74110')**5<16
    assert a<F('7.8924')*F('1.74110')*T/W and d<F(35,3)-J/(81*W)
    assert l<F(14,5)*(F(5,3)-B/(9*W))
    c=F('1.19')
    assert 20*l>7*c*v*v
    for t in [u,v]:
        assert F('9.019')<a+d*t-c*t**3-(3*c/2)**2/(4*(20*l-7*c*v*v))
    print(y,a,d,l)
row([70,64,116,101,100],'9.0604 0 1.4 0 .2')
row([71,73,117,100,100],'8.908 .776 1.5 .2 .3')
row([72,88,117,99,100],'8.68 1.69 1.52 .3 1')
for P in (Poly([10,-18,2,2,2,5]),Poly([1,-2,-2,-2,18,-10])):
    for i in range(4):
        f=P((x+i)/4)
        for k in range(6):
            assert sum(f[j]*comb(k,j)/comb(5,j) for j in range(k+1))>0
a=F('1.05548')
assert F('7.8924')**5*27**5*1024**4<1280**5*77**4*4
assert F('1.3195')**5<4 and F(10,3)*F('.3195')*a*a<F('1.19')
assert 16<a**5+F(10,3)*F('1.3195')*a**3+F('9.019')*a
assert a**5<F('1.31')
print("Three beta tests, 48 Bernstein signs and scalar bounds passed.")
