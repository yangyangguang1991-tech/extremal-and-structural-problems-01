from flint import fmpz_poly
from fractions import Fraction as F
X=fmpz_poly([0,1])
def verify(p,expected):
    scale,fac=p.factor()
    got=sorted({F(-int(q[0]),int(q[1])) for q,m in fac if q.degree()==1 and q[0]})
    assert got==expected,(got,expected)
    print("nonzero rational roots",*got)
# Newton sums via their closed polynomial, using signed integer coefficients.
from math import comb
def power(j,x,y):
    return sum((-1)**k*(j*comb(j-k,k)//(j-k))*x**(j-2*k)*y**k for k in range(j//2+1))
for n in (4,6,7,8):
    verify(power(n,3*X,3*(X**2-1))-3**n*X,[-2,-1,1,2] if n==7 else [1,2])
# S4=x implies 2 y^2 = 4 x^2 y + x - x^4.
# Reduce 2^j times S_j in the basis (1,y).
A=[2+0*X,2*X]
B=[0*X,0*X]
for j in range(2,7):
    A.append(2*X*A[-1]-2*(X-X**4)*B[-2])
    B.append(2*X*B[-1]-4*A[j-2]-8*X**2*B[-2])
    if j in (5,6):
        f=2**j*X-A[j]
        g=B[j]
        k,l=((3*X**4-5*X+2,10*X**2) if j==5 else (3*X**5-5*X**2+2,10*X**3-2))
        assert f*l==g*k
        verify(2*f**2-4*X**2*f*g+(X**4-X)*g**2,[-1,1,2] if j==5 else [1,2])
assert [j for j in range(1,61) if power(j,-2,3)==-2]==[1,2,5]
U=lambda j:15-6*2**j+(-3)**j
assert [j for j in range(1,101) if not U(j)]==[1,2,4]
c=[1,0,7]
for n in range(3,101):c.append(7*c[-2]-6*c[-3])
assert all(U(j+3)==-60*v for j,v in enumerate(c))
assert all(U(2*j)%2==U(4*j)%4==0 for j in range(1,101))
print("Exceptional trace and cubic witness verified")
