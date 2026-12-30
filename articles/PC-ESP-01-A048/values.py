"""Direct image counts and orbit controls for rank eighteen. No exchange graph is used."""
from fractions import Fraction
from itertools import combinations
from math import prod
from functools import reduce
from operator import xor
if not __debug__:raise RuntimeError('Enable assertions.')

def cube(c):
    # Count the subsets with nonzero weight only. Each rank-three image is a
    # pair of complementary parallel planes in seven possible directions.
    planes={}
    value=sum(x**8 for x in c.values())+14*sum(x**4*y**4 for x,y in combinations(c.values(),2))
    for a,b,d,e in combinations(sorted(c),4):
        if a^b^d^e:continue
        f=prod(c[x] for x in (a,b,d,e))
        value+=168*f*f
        planes.setdefault(tuple(sorted((a^b,a^d,a^e))),[]).append(f)
    total=sum(f*g for v in planes.values() for f,g in combinations(v,2))
    assert total%7==0
    return value+1344*(total//7)

def exact(c):
    # Direct character test. Diagonal matching embeds this label group linearly.
    d=32
    s=0
    for w in range(d):
        b=[c.get(x,0)*c.get(x^w,0) for x in range(d)]
        for y in range(d):
            s+=sum(t*(-1)**((i&y).bit_count()) for i,t in enumerate(b))**4
    assert s%d==0
    return s//d

A=[200,10,10,10,9,8,8,8,7,6,6,6,5,5,5,4,3,2]
S=sum(x*x for x in A)
assert S==40834
def samples(v):
    return dict(enumerate(A[:16]))|{16:A[16],16^v:A[17]}
p=cube(samples(1))
for v in range(1,16):
    f=samples(v)
    assert exact(f)==cube(f)
    assert (cube(f)==p)==(v<=3)
assert Fraction(p,S**4)==Fraction(320166152309275163,347534329548848642)
print('Normalized example:',Fraction(p,S**4))
reps=(0,4,8,13,16,17)
counts=[0,0]
for mask in range(64):
    c={i:x for i,x in enumerate(A+[0]*14)}
    for j,i in enumerate(reps):
        if mask>>j&1:c[i],c[i^2]=c[i^2],c[i]
    f={i:x for i,x in c.items() if x}
    assert cube(f)==p==exact(f)
    d=reduce(xor,(i for i,x in c.items() if x in (200,9,7,4,3,2)))
    assert d==(2 if mask.bit_count()%2==0 else 0)
    counts[d==0]+=1
print('Split by the six simple eigenvalues:',counts)
assert counts==[32,32]
# Every exceptional type tested again with both choices for each exterior tie.
n=0
for i in range(16):
    if i.bit_count()%2!=1:continue
    for gap in range(8):
        a=[32]*16
        for j in range(4):
            cut=4*j+1+2*((i>>j)&1)
            for z in range(cut,16):a[z]-=1
            if gap>>j&1:
                for z in range(4*j+4,16):a[z]-=1
        for y in (a[-1],a[-1]-1):
            for z in (y,y-1):
                vals=[cube(dict(enumerate(a))|{16:y,16^v:z}) for v in (1,2,3)]
                assert len(set(vals))==1
                n+=1
print('Exceptional patterns with exterior ties:',n)
assert n==256