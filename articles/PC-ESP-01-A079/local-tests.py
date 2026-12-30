"""Exact disk tests with coefficients obtained by three independent samples."""
from fractions import Fraction as Q
def check(c):
    if not c: raise ArithmeticError()
def terms(n,r,M,L,K):
    D=(n-2)*(n-1)
    p=[2*n*n,-2*n*(n-1)*r,D*r*r]
    q=[6*n*n,-4*n*n*r,n*(n-1)*r*r]
    def value(x):
        def parts(y):return y[0]+y[1]*x+y[2]*(2*x*x-1),y[1]+2*y[2]*x
        f,g=parts(p)
        u,v=parts(q)
        return (M+L*r*r)*(f*f+(1-x*x)*g*g)-L*(u*u+(1-x*x)*v*v)-K*(u*f+(1-x*x)*g*v)
    l,m,h=[value(Q(i)) for i in (-1,0,1)]
    return (h+l)/2-m,(h-l)/2,m
def good(A,B,C):
    if A<=0 or abs(B)>=2*A:return A+C>abs(B)
    return 4*A*C>B*B
for args in [(Q(47,20),0,1,0),(Q(2),9,0,4)]:
    rows=[terms(n,*args) for n in range(7,17)]
    for d,Z in [(4,[a for a,b,c in rows]),(8,[4*a*c-b*b for a,b,c in rows])]:
        for i in range(d+1):
            check(Z[0]>0)
            Z=[v-u for u,v in zip(Z,Z[1:])]
        check(not any(Z))
    print('All forward signs positive at radius',args[0])
check(good(*terms(6,Q(49,20),0,1,0)))
counts=[0]*10
for k in range(2000,2450):
    r=Q(k,1000)
    h=r+Q(1,1000)
    for i in range(10):
        if good(*terms(6,r,3-4*h*h/27,Q(i,100),1)):
            counts[i]+=1
            break
    else: raise ArithmeticError()
print('Sixth degree, price histogram',counts)
check(counts==[260,2,3,3,4,6,11,19,45,97])
for t in map(Q,range(6)):
    for j,l in enumerate((8*t-4,3*t)):
        y=(5*t+1)*(5-t)*((5*t-1)**2-(1+t)**2)-(2+4*t)*l*(5*t-1)**2
        f=(2*t-1)*(-460*t**3+248*t**2+124*t-8) if j==0 else 3*t*(1-t)*(140*t**2-62*t-22)
        check(y==f)
print("Local identities verified by exact polynomial interpolation")
