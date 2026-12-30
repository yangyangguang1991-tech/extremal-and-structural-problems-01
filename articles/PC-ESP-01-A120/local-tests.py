"""Rooted magnetization coefficients by an exact Walsh transform and a truncated series quotient."""
from collections import Counter
from itertools import combinations_with_replacement,product
from fractions import Fraction as Q
from math import factorial,prod
def require(ok):
    if not ok:raise ValueError("Unexpected comparison")
def idx(s):
    for a in combinations_with_replacement(range(5),s):
        yield tuple(a.count(i) for i in range(5))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def mult(a,b):
    r=Counter()
    for x,c in a.items():
        for y,d in b.items():
            if sum(x)+sum(y)<=5:r[plus(x,y)]+=c*d
    return r

def fields(q):
    pairs=[]
    # Trivialize both spanning paths and put all monodromy on return edges.
    for i in range(q):
        for a,b,k in ((1,2,0),(3,4,1)):
            j=2*k+1-i if q==3 and i in (k,k+1) else i
            pairs.extend([(i,a*q+i),(a*q+i,b*q+i),(b*q+i,j)])
    m=5*q
    W=[1<<sum(((v>>a)^(v>>b))&1==0 for a,b in pairs) for v in range(1<<m)]
    for i in range(m):
        h=1<<i
        for j in range(1<<m):
            if j&h:continue
            W[j],W[j+h]=W[j]+W[j+h],W[j]-W[j+h]
    powers=[]
    for i in range(5):
        rows=[Counter({0:1})]
        for _ in range(5):
            r=Counter()
            for v,h in rows[-1].items():
                for j in range(q):r[v^(1<<(q*i+j))]+=h
            rows.append(r)
        powers.append(rows)
    zero=(0,)*5
    even=Counter()
    odd=[Counter() for _ in range(m)]
    for degree in range(1,6):
        for a in idx(degree):
            den=prod(factorial(x) for x in a)*W[0]
            masks=[(sum(v for v,c in t),prod(c for v,c in t)) for t in product(*(powers[i][k].items() for i,k in enumerate(a)))]
            if degree%2:
                for i in range(m):odd[i][a]=Q(sum(c*W[v^(1<<i)] for v,c in masks),den)
            else:even[a]=Q(sum(c*W[v] for v,c in masks),den)
    inv=mult(even,even)
    for a,v in even.items():inv[a]-=v
    inv[zero]=1
    return [mult(row,inv) for row in odd]

if __name__=="__main__":
    base=fields(1)
    cover=fields(3)
    for j,total,repeated in ((1,75,15),(3,525,465),(5,1890,1890)):
        diff=[]
        rep=0
        for a in idx(j):
            for i,series in enumerate(cover):
                b=i//3
                diff.append((-1)**(j//2)*(series[a]-base[b][a])*prod(factorial(x) for x in a))
                rep+=int(a[b]>0 or max(a)>1)
        require(len(diff)==total and rep==repeated and min(diff)>0)
        print("Order",j+1,"checked",len(diff),"repeated",rep,"minimum",min(diff))
