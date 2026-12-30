"""Exact Bernstein lower bounds for the radial inequality."""
from fractions import Fraction as F
from math import comb

def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,t in enumerate(a): out[i]+=t
    for i,t in enumerate(b): out[i]+=t
    return out
def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out

def bernstein(p):
    d=len(p)-1
    return [sum(p[k]*F(comb(i,k),comb(d,k)) for k in range(i+1))
            for i in range(d+1)]

def split(row):
    a,b=[],[]
    while row:
        a.append(row[0])
        b.append(row[-1])
        row=[(x+y)/2 for x,y in zip(row,row[1:])]
    return a,b[::-1]

c=F(3,14)
up=[1+c,-c]
dn=[1-c,c]
u,v=mul(up,up),mul(dn,dn)
w=add(u,mul([1,-1],v))
f=add(mul(w,[F(1,2*n+1) for n in range(21)]),mul([-1],add(u,v)))
if f[0]!=0: raise ValueError("constant coefficient")
rows=[bernstein(f[1:])]
for _ in range(4): rows=[v for r in rows for v in split(r)]
bound=min(map(min,rows))
if bound<=0: raise ValueError(bound)
print(len(rows),len(rows[0]),int(10**8*bound))
