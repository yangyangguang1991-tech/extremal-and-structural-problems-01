"""Exact scalar checks for the rank-eight comparison, Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,comb
planes=[A for A in combinations(range(8),4) if A[0]^A[1]^A[2]^A[3]==0]
assert len(planes)==14
for A in combinations(range(8),3):
    assert sum(set(A)<=set(B) for B in planes)==1
    for signs in product(range(2),repeat=3):
        assert sum(tuple(int(i in B) for i in A)==signs for B in planes)==(1 if len(set(signs))==1 else 2)
print("All 448 triple occupancies agree.")
for x,num,den in [
    ([20]+[8]*5+[5,2],20210489335,44960303143),
    ([36]+[12]*5+[4,1],6919701889537,17082424681921),
    ([18,12]+[10]*5+[1],56328957305,97960862169),
    ([72,64]+[8]*5+[1],7358843871903745,8497005096998401),
    ([9,6]+[3]*5+[1],343982053,705911761),
    ([19,16,12,8]+[2]*4,355721974945,500246412961),
    ([20]*4+[9,7,3,1],3020532869,3978455625)]:
    total=sum(v*v for v in x)
    p=7*sum(t**4 for t in x)**2-6*sum(t**8 for t in x)+1344*prod(x)
    p+=168*sum(prod(x[i]**2 for i in A) for A in planes)
    direct=sum(sum((-1)**((j&z).bit_count())*x[j]*x[j^u] for j in range(8))**4 for u,z in product(range(8),repeat=2))
    assert direct==8*p and F(p,total**4)==F(num,den)
    print(x,F(p,total**4))
for l,h,row in [(0,2,[307200,378880,411648,405504,360448,276480,190080]),
                (2,3,[190080,146880,103072,63216,34152,26140,54570]),
                (3,4,[54570,83000,147872,264576,453632,742400,1167360])]:
    for k in range(7):
        y=F(k,6)
        x=(l+(h-l)*y)/4
        v=sum(row[j]*comb(6,j)*y**j*(1-y)**(6-j) for j in range(7))
        assert v==15*4**6*(5+14*x-38*x*x+38*x**6)
print("Bernstein identity on all three subintervals verified by degree.")

from collections import Counter
F4=frozenset(range(4))
blocks=[(frozenset([0,j]),F4-{0,j}) for j in [1,2,3]]
counts=Counter()
for E in product(*blocks):
    inside=set.intersection(*(set(e) for e in E))
    T=frozenset.union(*E)
    assert (len(inside),len(T)) in {(1,4),(0,3)}
    counts[len(T)]+=1
    if len(T)==4: continue
    for u in product([F(0),F(1,2),F(4,3),F(3)],repeat=4):
        def weight(e): return prod(u[i] for i in e)
        S=[weight(e)+weight(f) for e,f in blocks]
        if not all(S):continue
        pp=[weight(e)/s for e,s in zip(E,S)]
        p=prod(pp)
        assert p*prod(S)==weight(T)**2
        for x,s,e in zip(pp,S,E):
            assert weight(T)*x*s==weight(T)*weight(e)
        assert all(x*y>=p for x,y in combinations(pp,2))
assert counts==Counter({3:4,4:4})
print("The eight orientations and the triangle identity agree.")
