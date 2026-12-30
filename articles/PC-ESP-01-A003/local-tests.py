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
def check(n,p,i,seq):
    rows=[interpolate(range(j,len(seq),p),seq[j::p]) for j in range(p)]
    assert all(len(row)==n+1 for row in rows)
    for l in range(n+1):
        vals=[r[l] for r in rows]
        period=next(d for d in range(1,p+1) if vals[d:]+vals[:d]==vals)
        assert period==(p if i==l else 1),(n,p,i,l,vals)

def series(D,Qmax,axes):
    a=[1]*(Qmax+1)
    for c in axes:
        if c=="third":
            v=0
            for j,x in enumerate(a):
                a[j]=x+3*v
                v+=x
        elif c=="signed":
            for j in reversed(range(D,len(a))):a[j]+=a[j-D]
            for j in range(D,len(a)):a[j]+=a[j-D]
        else:
            for j in range(c,len(a)):a[j]+=a[j-c]
    return a
def test(n,p):
    m=(n+1)*p
    D=p-1
    @lru_cache(None)
    def cap(w,mode):
        # Use the binomial transform for the zero-cost widths.
        out=[0]*m
        for h in range(w+1):
            axes=[1]*(n-1-h-(mode is not None))
            if mode is not None:axes.append(mode)
            c=series(D,m*D,axes)
            for k in range(m):
                out[k]+=comb(w,h)*k**h*sum(c[D*k%p:D*k+1:p])
        return out
    def minus(w):
        return [u+2*v for u,v in zip(cap(w,"third"),cap(w,"signed"))]
    for i in range(n):
        seq=[0]*m
        for w in range(i+1):
            vals=minus(w) if (i-w)%2 else cap(w,None)
            seq=[a+comb(i,w)*b for a,b in zip(seq,vals)]
        check(n,p,i,seq)
        if i<n-1:check(n,p,None,[a+b for a,b in zip(cap(i,None),minus(i))])
    return (n,n-1)
rows=[test(n,p) for p in range(2,12) for n in range(2,8)]
print("Isolated coefficients",sum(a for a,b in rows),"period-neutral groups",sum(b for a,b in rows))
