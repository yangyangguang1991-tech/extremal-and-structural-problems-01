"""Integer square roots eliminate the scalar X before sign testing."""
from fractions import Fraction as Q
from math import isqrt
T=10**170
def root(q,up):
    return Q(isqrt(q.numerator*T*T//q.denominator)+up,T)
def DG(x):
    V=x*x+x+1
    W=V*V-x**3
    B=(x*x+1)*(x+1)
    return ((x+1)**4*(B+2*x*x)**2/(16*x**3*V**3),V**9/(x**3*W**2*B**2))
def sign(x):
    d,g=DG(x)
    marks=[]
    for h in [0,1]:
        s=root(d*g,h)
        X=(s-1+root(s*(s+2),h))/2
        assert X>0
        marks.append(X**3/(1+X)-g)
    if marks[0]>0:return 1
    if marks[1]<0:return -1
    raise ArithmeticError("indeterminate sign")
a,b=Q(7),Q(13)
assert sign(a)==-1 and sign(b)==1
for _ in range(285):
    m=(a+b)/2
    if sign(m)>0:b=m
    else:a=m
assert b-a<Q(1,10**80)
assert Q(11626363254958998887,10**18)<a<b<Q(11626363254958998888,10**18)
lo,hi=DG(a)[0],DG(b)[0]
F=10**75
m,n=F,2*F
while n-m>1:
    k=(m+n)//2
    if Q(k,F)**6<lo:m=k
    else:n=k
assert Q(m,F)**6<lo<hi<Q(n,F)**6
assert m//10**15==1036425091174407662560924871143431636183453825703873004860510
print("floor(10^75 x) =",a*F//1)
assert a*F//1==b*F//1
print("floor(10^75 C) =",m)
print("All strict comparisons passed.")
