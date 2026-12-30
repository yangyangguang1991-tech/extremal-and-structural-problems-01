from math import comb
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter

def interpolate(xs,ys):
    out=[Q(0)]*len(xs)
    for x,y in zip(xs,ys):
        a=[Q(y)]
        for z in xs:
            if x==z:continue
            a=[(v-z*w)/(x-z) for v,w in zip([Q(0)]+a,a+[Q(0)])]
        out=[u+v for u,v in zip(out,a)]
    return out
# Integer inequalities for the Minkowski sum of two triangles.
def normal_planes(k,z):
    A=3*z
    B=2*k-A
    u=[(0,0),(1,0),(0,1)]
    v=[(0,0),(3,1),(1,4)]
    for t in (u,v):
        for (x,y),(s,r) in zip(t,t[1:]+t[:1]):
            a,b=r-y,x-s
            c=A*max(a*l+b*m for l,m in u)+B*max(a*l+b*m for l,m in v)
            yield 2*a,2*b,c
def count(k):
    result=0
    for z in range(2*k//3+1):
        planes=list(normal_planes(k,z))
        for x in range(3*k+1):
            u,v=0,4*k
            for a,b,c in planes:
                if b>0:v=min(v,(c-a*x)//b)
                elif b<0:u=max(u,-((a*x-c)//b))
                elif a*x>c:v=-1
            result+=max(v-u+1,0)
    return result
seq=[count(k) for k in range(37)]
assert seq[1:13]==[8,34,92,184,338,558,831,1218,1705,2255,2980,3839]
for j in range(3):
    xs=range(j,12,3)
    row=interpolate(xs,[seq[k] for k in xs])
    assert row[3]==Q(17,9) and row[2]==Q(23,6)-Q(2*j%3,6)
    assert all(sum(a*k**h for h,a in enumerate(row))==seq[k] for k in range(j,37,3))
    print("Residue",j,"coefficients in ascending order",*[str(q) for q in row])
print("Verified all 37 dilations, including zero.")
