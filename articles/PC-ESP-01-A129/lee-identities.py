"""Check the rational eliminations for the two-matrix problem, order three."""
from fractions import Fraction as Q
def test(x):
    a=x+1/x
    V=x*x+x+1
    W=V**2-x**3
    B0=(x*x+1)*(x+1)
    B=B0/x**2
    h=x/V
    tau=x**3/V**2
    s=(a+1)**2/(a*a*(a+2))
    t=1/(1-tau)
    w=t*t/B**2
    y=(1-h*h)*w
    assert B**2-a*(a+2)*B+a*a*(a+2)==0 and 1/s==tau*B*B
    assert ((t-y)*y-w)/w==x*x*(x*x+1)*(x**3-x**2-x-1)/W**2
    G=t*t*s/(h*tau)
    L2=t*(1+1/B)**2/(1+2/B)
    D=G*(1+tau)**4/(16*L2*L2)
    F=B0+2*x**2
    assert G==V**9/(x**3*W**2*B0**2)
    assert D==(x+1)**4*F**2/(16*x**3*V**3)
    V1=2*x+1
    W1=2*V*V1-3*x*x
    B1=3*x*x+2*x+1
    P=x**6-2*x**5-5*x**4-9*x**2-6*x-3
    assert (9*V1/V-3/x-2*W1/W-2*B1/B0)*V*x*W*B0==(x**3+x+1)*P
    assert (4/(x+1)+2*(B1+4*x)/F-3/x-3*V1/V)*(x+1)*F*x*V==P
    return D
for i in range(1,201): test(Q(i,3))
for x in [Q(3,2),Q(7)]:
    print(x, test(x), Q(8000,6561)-test(x))
    assert test(x)<Q(8000,6561)
print('All rational identities passed at 200 distinct arguments.')
