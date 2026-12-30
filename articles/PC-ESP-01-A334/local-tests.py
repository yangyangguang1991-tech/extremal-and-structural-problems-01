"""Reduced row cutoffs by an exhaustive search in signed unit classes."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, factorial
# 20 terms in the two alternating arctangent sums.
def atan(n,k):
    return sum(Q((-1)**j,(2*j+1)*n**(2*j+1))for j in range(k))
lo=16*atan(5,20)-4*atan(239,21)
hi=16*atan(5,21)-4*atan(239,20)
def sinc(x,n):
    return sum((-x*x)**j/factorial(2*j+1) for j in range(n+1))
for t,limit,want in [(3,7,[7]),(4,17,[15]),(5,33,[11,13,31])]:
    passing=[];strict=[]
    for d in range(2*t+1,limit+1):
        units=[x for x in range(1,(d+1)//2)if gcd(d,x)==1]
        upper={r:sinc(lo/d,6)/(r*sinc(hi*r/d,7)) for r in units}
        lower={r:sinc(hi/d,7)/(r*sinc(lo*r/d,6)) for r in units}
        for tail in combinations(units[1:],t-1):
            X=(1,)+tail
            if all(sum(upper[min(y*pow(x,-1,d)%d,-y*pow(x,-1,d)%d)] for y in X if y!=x)>=1 for x in X):
                if d not in passing:passing.append(d)
                if all(sum(lower[min(y*pow(x,-1,d)%d,-y*pow(x,-1,d)%d)] for y in X if y!=x)>1 for x in X):
                    if d not in strict:strict.append(d)
    print('Group size and periods surviving an upper bound',t,passing)
    print('Periods with a strictly feasible example',strict)
    assert passing==want
d=11
v=sum(sinc(lo/d,6)/(r*sinc(hi*r/d,7)) for r in (3,4,5))
assert v<Q(97,100)
print('Modulus 11, four vertices, deficient row upper bound in millionths',1+int(10**6*v))
print('The powers of two at 7, 15 and 31 attain one by telescoping.')
from itertools import product
q=11
supports={a:[{(j*q//a+r)%q for j in range(a)}for r in range(q)]for a in (1,3,4,5,9)}
hits=0
for shifts in product(range(11),repeat=4):
    chosen=[supports[a][r] for a,r in zip((1,3,4,5,9),shifts[:2]+(0,)+shifts[2:])]
    hits+=int(all(sum(x in s for s in chosen)==2 for x in range(11)))
print('Complete tests with shift of four fixed, hits',11**4,hits)
assert hits==0
