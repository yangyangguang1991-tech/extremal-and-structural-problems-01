"""Exact local and exponent checks for the six-cycle volume estimate."""
from fractions import Fraction as F
from itertools import permutations, combinations
from math import prod

def require(test):
    if not test:
        raise ArithmeticError("A six-cycle assertion failed")

def dot(a,b,indices):
    return sum(2 if a[i]==b[i] else -1 for i in indices)

indices=range(3)
roles=list(permutations(indices))
twins=overlaps=0
for a,b in combinations(roles,2):
    if abs(dot(a,b,indices))>1:
        continue
    twins+=1
    require(dot(a,b,indices)==0 and sum(x==y for x,y in zip(a,b))==1)
    for c in roles:
        require(max(abs(dot(a,c,indices)),abs(dot(b,c,indices)))>1)
        for ij in combinations(indices,2):
            overlaps+=1
            require(max(abs(dot(a,c,ij)),abs(dot(b,c,ij)))>1)
require((twins,overlaps)==(9,162))
# For a fixed pair of labels there are six injections of roles.
assign=list(permutations(indices,2))
valid=[(a,b) for a,b in combinations(assign,2) if abs(dot(a,b,[0,1]))<=1]
require(len(valid)==6)
for a,b in valid:
    require(sum(x==y for x,y in zip(a,b))==1)
    for c in assign:
        require(max(abs(dot(a,c,[0,1])),abs(dot(b,c,[0,1])))>1)
# Degree two by itself allows overlap seven. This checks the exceptional example.
cycle=[{0:0,1:1,2:2},{0:0,2:1,3:2},{0:0,3:1,1:2}]
require(all(dot(a,b,a.keys()&b.keys())==1 for a,b in combinations(cycle,2)))
require(all(sum(len(x.keys()&y.keys()) for y in cycle)==7 for x in cycle))
# With degree at most one, any pair has zero external neighbors.
require(max(3+2,6)==6)
alpha=[1-F(k,6*(k+5)) for k in range(11)]
def check(top):
    T=[6]+[k+5 for k in range(3,top+1)]
    beta=[F(1)]+alpha[2:top+1]
    for k in range(2,top+1):
        if k>=3:
            require(max(3+k-1+min(3,k-1),6+k-1)==T[k-2])
        require(6*(1-beta[k-1])==F(k,k+5)<=F(4,6))
    require(all(1>=x>y>0 for x,y in zip(beta,beta[1:])))
    # The powers of the successive ratios are measured in ninths.
    powers=[18-t for t in T]
    left=prod((b/a)**n for a,b,n in zip(beta,beta[1:],powers))
    exponents=[x-y for x,y in zip(powers,powers[1:]+[0])]
    require(left==prod(b**n for b,n in zip(beta[1:],exponents)))
    return left,T,exponents

left,T,exponents=check(7)
require(T==[6,8,9,10,11,12] and exponents==[2,1,1,1,1,6])
right=prod(alpha[1:8])**2
require(left/right==alpha[7]**4/(alpha[1]**2*prod(alpha[3:7]))<1)
B18=12**9*right
require(F(327578,100000)**18<B18<F(327579,100000)**18)
# A sharper version can use ten neighbors. At eleven the 4/6 case no longer suffices.
improved,steps,power=check(10)
require(power==[2,1,1,1,1,1,1,1,3])
require(improved==alpha[2]**2*prod(alpha[3:10])*alpha[10]**3<left)
bound=12**9*improved
lower=next(i for i in range(3250000,3270000) if (i+1)**18>bound*10**108)
require(F(lower,10**6)**18<bound<F(lower+1,10**6)**18)
print("Orthogonal pairs",twins)
print("Two-label overlap tests",overlaps)
print("Compatible pairs of role restrictions",len(valid))
print("Degree-two overlap example",7)
print("Thresholds",*T)
print("Exponents in ninths",*exponents)
print("Exact ratio below one",left/right)
print("Verified base interval (3.27578, 3.27579)")
print("Thresholds through degree ten",*steps)
print("Exponents in ninths",*power)
print("Sharper base interval (3.%06d, 3.%06d)"%(lower-3000000,lower+1-3000000))
