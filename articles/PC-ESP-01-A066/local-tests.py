"""Rational interval estimates for the six-direction argument."""
from fractions import Fraction as Q
from itertools import product

def require(condition):
    if not condition:raise ArithmeticError("comparison failed")
# The six rays are written with unnormalized coordinates and squared normalizers.
V=[((1,0),1),((0,1),1)]+[((1,j),2) for j in (1,-1,1j,-1j)]
for i,j,k,l in product(range(2),repeat=4):
    # Multiplying by four keeps real and imaginary parts integral, all below 32.
    total=sum((4//(d*d))*a[i].conjugate()*a[j]*a[k].conjugate()*a[l] for a,d in V)
    require(total==4*((i==j and k==l)+(i==l and j==k)))
print("All sixteen fourth moments passed.")
lo,hi=Q(173205,100000),Q(173206,100000)
require(lo*lo<3<hi*hi)
c0,c1=1+lo/2,1+hi/2
u0,u1=(3-hi)/6,(3-lo)/6
A=(c0-1)/6+u0**2
D=(2*c1*c1+4*c1+Q(5,2))/12-(u0+u0*u0)/4
require(A>Q(18,100) and D<Q(142,100))
for end in (Q(1,8),Q(7,50)):
    require(A-D*end>0)
    require(1-(2+2*c1)*end>0)
    require(c0>(1+c1)*end)
    require(2<(1+c0)*(1-end))
    print("Endpoint",end,"strict lower bound on A-Dq",A-D*end)
