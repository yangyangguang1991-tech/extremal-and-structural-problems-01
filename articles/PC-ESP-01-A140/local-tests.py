from itertools import combinations
from fractions import Fraction as F
from math import prod
def S(t):return sum(F(1,j) for j in t)
target=F(19,8)
def admissible(t):
    T=set(t)
    if sum(i%2 for i in t)>4 or sum(1-i%2 for i in t)>4:return False
    if any(all(i+j in T for j in range(5)) for i in t):return False
    if {1,2,3,4}<=T:return False
    if {3,6,7,8,9}<=T:return False
    if {1,2,3,5,6}<=T and any(j in T for j in range(7,11)):return False
    if {1,2,3,5,7,8}<=T and T.intersection({10,12}):return False
    return True
best=max((S(t),t) for k in range(1,8) for t in combinations(range(1,17),k) if admissible(t))
print("noninitial pattern",best,"deficit",target-best[0])
assert target-best[0]==F(1,1320)
X=F(3,4)
assert 4**16<13**9 and F(4,39)>F(64,625)
assert (1-X)*(X**2+F(8,5)*(X+1))**2/9==F(72361,230400)<F(1,3)
bases=(1,5,9,-7,-8)
coefs=(15470,-2856,455,3315,-2240)
assert sum(bases)==sum(x**3 for x in bases)==0
values=[sum(x**n*c for x,c in zip(bases,coefs)) for n in range(9)]
assert values==[14144,0,0,0,0,35642880,0,3920716800,0]
assert S([j for j,v in enumerate(values) if v==0])==target
print("example",values)
for k in range(2,25):
    m=k//2
    def p(x):
        Q=prod(x*x-i*i for i in range(1,m+1))
        return x*Q+F(1,1000) if k%2 else Q+x/1000
    for i in range(-m,m+1):
        if i or k%2:assert p(i-F(1,4))*p(i+F(1,4))<0
# Direct coefficients of the product from the symmetric sums of each quadratic.
for a in range(-4,5):
    for b in range(-4,5):
        z=a*a+b*b
        p,q=-b*b,-a*a
        B=p+q+a*b-(a+b)**2
        C=a*q+b*p-(a+b)*(p+q+a*b)
        D=p*q-(a+b)*(a*q+b*p)
        assert C==0 and B*z+2*D==a*b*(a-b)**2
print("23 simple-root perturbations and 81 factor tests")
