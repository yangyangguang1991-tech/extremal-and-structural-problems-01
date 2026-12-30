"""Exact identity check for the phase system, after normalizing the second gap to one."""
from fractions import Fraction as F

def require(condition):
    if not condition:
        raise ArithmeticError("flatness identity failed")

def coeff(x, y):
    # Divide the derivative of C_ij in direction k by u_j u_k.
    return 2/(x**2*(y-x)**2) - 2*(1/(y-x)-1/y)/x**3

def triple(x, y, a, b, c):
    # The cross derivative of the row Z, divided by u_j u_k.
    return coeff(x, y)*(b-a) + ((c-b)/(y-x)**2-(c-a)/y**2)/x**2

def lift(x, y):
    # Divide D_k L_j by u_j u_k, now measuring the gaps from p.
    return 2/((y-x)**2*x) - 1/((y-x)*x**2) + 1/(x**2*y)

n = 0
for j in (-4,-3,-2,-1,2,3,4,5):
    x,y = F(j),F(1)
    require(coeff(x,y)==coeff(y,x)==2/(x*y*(y-x)**2))
    require(coeff(x,y)==1/(x*(y-x))**2 + 1/(y*(x-y))**2 - 1/(x*y)**2)
    for a,b,c in ((1,0,0),(0,1,0),(0,0,1)):
        require(triple(x,y,a,b,c)==triple(y,x,a,c,b))
    require(lift(x,y)==lift(y,x)==(x+y)/(x*y*(y-x)**2))
    n += 6
print(n,"exact evaluations in six polynomial identities")
