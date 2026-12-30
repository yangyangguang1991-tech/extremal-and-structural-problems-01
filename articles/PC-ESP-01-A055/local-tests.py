"""Exact endpoint and orbit checks. No source program is imported."""
from itertools import combinations
from fractions import Fraction as Q

def check(q):
    if not q:raise ArithmeticError("failed comparison")
def purity(a):
    d=len(a)
    n=0
    for h in range(d):
        col=[a[j]*a[j^h] for j in range(d)]
        m=1
        while m<d:
            for j in range(d):
                if not j&m:col[j],col[j+m]=col[j]+col[j+m],col[j]-col[j+m]
            m*=2
        n+=sum(c**4 for c in col)
    return Q(n,d*sum(c*c for c in a)**4)

from itertools import combinations_with_replacement,product
from math import prod

def mark_test():
    sample=[12,12,12,12,12,6,6,1]
    check(sum(x**2 for x in sample)==793)
    val=purity(sample)
    check(val==Q(233217289153,395451064801))
    print("Matched purity",val)
    masks=list(product(range(2),repeat=3))
    count=0
    for c,b,a in combinations_with_replacement([Q(i,4) for i in range(4,25)],3):
        s=(b-1)*(c-1)
        if s>1:continue
        top,K,H,L=1+a*b*c,c+a*b,b+a*c,a+b*c
        check(top>=K>=H>=L)
        for t in (K,H,L):
            h0=1-s
            h=(a+min(t,H)-L,b+max(0,t-H),c)
            check(0<=h0<=min(h) and sum(h)-h0==t)
            B=K-t+max(0,H-t)
            gap=top-t-s-B
            check(gap>=0)
            for M in masks:
                weight=prod(y for i,y in zip(M,[a,b,c]) if i)
                affine=h0+sum(y-h0 for i,y in zip(M,h) if i)
                add=(s if sum(M)==0 else 0)+(K-t)*M[0]*M[1]+max(0,H-t)*M[0]*M[2]+gap*prod(M)
                check(weight<=affine+add)
            check(sum(max(0,y-t) for y in (top,K,K,H,H,L,L))==top-t+2*B)
            count+=1
    print("Thresholds with all eight mark patterns",count)
if __name__=="__main__":mark_test()
