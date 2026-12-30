from fractions import Fraction as F
from itertools import combinations
from math import prod
def S(*I):return sum(F(1,i) for i in I)
target=F(61,30)
special=(1,2,4,6,7)
assert (S(*special)+S(1,2,5,6,8))/2==F(3403,1680)<target
# First five positions in any admissible zero list, with the proven structural exclusions.
heaviest=0
for k in range(1,6):
    for t in combinations(range(1,17),k):
        if max(sum(i%2 for i in t),sum(1-i%2 for i in t))>3:continue
        if any(all(a+i in t for i in range(4)) for a in t):continue
        if {1,2,3}<=set(t) and (k>4 or (k==4 and t[-1]%2==0)):continue
        if {1,2,4,5}<=set(t) and k>4:continue
        if {2,5,6,7}<=set(t):continue
        if t==special:continue
        assert S(*t)<=target
        if not {1,2,4}<=set(t) and t!=(1,2,3,5):heaviest=max(heaviest,S(*t))
assert heaviest==F(239,120)
print("proper coset complement bound",heaviest)
Q={k*k%16 for k in range(16)}
for A,B,C in [(2,-7,8),(-1,14,15)]:
    res=sorted({(A*x*x+B*x*y+C*y*y)%16 for x in Q for y in Q if (x+y)%2 or x%2})
    assert not Q.intersection(res)
    print("quartic residues",*res)
for p,m in ((7,8),(11,16)):
    points=1
    for x in range(p):
        a=x*(x*x-7*x+16)%p
        points+=1 if not a else 2*int(pow(a,(p-1)//2,p)==1)
    assert points==m
    print("reduction",p,points)
# Expand two linear terms and the conjugate trace by the binomial formula.
from math import comb
V=[]
for i in range(65):
    z=30*(216-189*2**i+56*3**i+(-6)**i)
    if 0<i<8:assert (z==0)==(i in (1,2,3,5))
    trace=F(2*sum(comb(i,2*j)*33**j for j in range(i//2+1)),2**i)
    v=-10080*(-trace/528+F(6**i,1716)+F((-7)**i,4368))
    assert v.denominator==1 and v%30==0
    if i<4:assert v==[30,0,0,0][i]
    else:assert v==51*V[-2]-34*V[-3]-336*V[-4]
    V.append(v)
print("quadratic example",len(V),"values")
