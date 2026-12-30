"""Rational checks of the two analytic ranges for two large amplitudes."""
from fractions import Fraction as F
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Use Python without -O")
grid = list(product(range(3),repeat=3))

def value(r,k):
    a,b,c=r
    h=a+b+c
    R=a*b+a*c+b*c
    Q=a*b*c
    S=a*a+b*b+c*c
    V=[b*c,a*c,a*b]
    W=F(11,2)*Q**2-F(3,4)-F(3,2)*h-5*R-10*Q
    W+=sum((x*x+4*Q*x+2*R*x+F(3,4)*x*x*(1+2*(h-x)+4*v))/2
            for x,v in zip(r,V))
    W+=sum(F(3,2)*(4*Q*v+v*v+F(3,4)*(v*v+2*Q*v)) for v in V)
    W+=3*sum(V[i]*V[j] for i in range(3) for j in range(i))
    assert W==F(11,2)*Q**2-F(3,4)-F(3,2)*h-5*R-F(49,4)*Q+F(7,8)*S+F(7,4)*h*R+F(5,4)*Q*h+F(33,4)*Q*R+F(21,8)*R**2
    z=b+c
    if k==0:
        return W+2*(1+z)**2+b*b+c*c-2*a*(1+z)+F(5,12)*(a*a-2*a*z)
    U=W-2*a*b-b*c-4*c*Q
    return U+(2+4*z-2*a if k==1 else 2+h)

def powers(k):
    d={u:value([F(8,3)+u[0],F(2,3)*(k>0)+u[1],F(u[2])],k) for u in grid}
    for axis in range(3):
        old=d.copy()
        for u in grid:
            x,y,z=(old[u[:axis]+(j,)+u[axis+1:]] for j in range(3))
            d[u]=(x,(4*y-3*x-z)/2,(x-2*y+z)/2)[u[axis]]
    return d

res=[]
for k in range(3):
    d=powers(k)
    if k==0:
        assert d[0,0,0]>1
        for i in (1,2):
            t=[0]*3
            t[i]=1
            assert -6<d.pop(tuple(t))<0
            t[i]=2
            assert d[tuple(t)]>27
        assert 1-2*F(36,4*27)>0
    assert min(d.values())>0
    res.append(str(min(d.values())))
assert 13*(4-11*F(1,8))/4<=1+13*(4-11*F(1,8)-2)
assert 13>=8
assert all(26*b*c<=1+2*b+c for b in (F(0),F(1,4)) for c in (0,b))
assert 1+2*F(1,4)+F(1,4)>=26*F(1,16)
assert F(5,4)-F(7,8)-F(2,16)>0
x=F(3,16)
assert 2*(F(21,8)+F(14,9))*x<F(37,8)
m=F(3,4)-F(37,8)*x+(F(21,8)+F(14,9))*x*x
assert m>0
print(json.dumps(dict(coefficients=81,negative=2,positive_minima=res,
                      half_vertex_margin=str(m)),indent=2))
