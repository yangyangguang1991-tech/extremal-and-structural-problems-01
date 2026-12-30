"""Integer half-spaces and cyclic convolution. All finite examples are local."""
from math import gcd
from fractions import Fraction as Q
from itertools import combinations
pts=set()
for j,lst in enumerate([[(0,0),(4,0),(0,1),(2,1)],[(0,0),(6,0),(0,1)]]+[[(-2,0),(2,0),(0,1)]]*2):
    for x,z in lst:
        a,b=5*x+z,-4*x-z
        for _ in range(j):a,b=120-b,a
        pts.add((a,b))
planes=set()
for (x,y),(s,t) in combinations(sorted(pts),2):
    g=gcd(t-y,s-x)
    for u in (-1,1):
        a,b=u*(t-y)//g,u*(x-s)//g
        w=a*x+b*y
        if all(a*h+b*k<=w for h,k in pts):planes.add((a,b,w))
assert len(planes)==13
for k in range(1,15):
    ct=0
    for i in range(-4*k,72*k+1):
        lo,hi=-8*k,65*k
        for a,b,c in planes:
            if b>0:hi=min(hi,(c*k-2*a*i)//(2*b))
            elif b<0:lo=max(lo,-((2*a*i-c*k)//(2*b)))
            elif 2*a*i>c*k:hi=lo-1;break
        ct+=max(0,hi-lo+1)
    assert 2*ct==9321*k*k+(10-k%2)*k+2
print("13 supporting lines, 14 counts certified")
# Direct feasible weights are given before any elimination.
for q in range(1,49):
    weights={}
    for a in range(1,q):
        g=gcd(a,q)
        weights[q//g,a//g]=Q((a*a+3*a+2)%11,13)
    for k in range(q):
        assert sum(Q(a*k%q,q)*Q((a*a+3*a+2)%11,13) for a in range(1,q))==sum(w*Q(a*k%d,d) for (d,a),w in weights.items())
    if q>1:
        f=[Q(k,q) for k in range(q)]
        assert f[0]<max(f)
g=[Q(v,25) for v in [0,1,7,13,19]]
# At residues 1 and 2 the odd coefficient system is [-3,-1;-1,3]/5.
a,b=5*(g[1]-g[-1]),5*(g[2]-g[-2])
x,y=(-3*a-b)/10,(-a+3*b)/10
assert x==Q(6,5) and y==0 and g[1]+g[-1]==Q(4,5)<abs(x)
mix=[Q(k%3,3)+2*Q(5*k%12,12) for k in range(12)]
W={3:1,12:2}
for k in range(12):
    assert mix[k]+mix[-k]==sum(w for d,w in W.items() if k%d)
    assert mix[k]-mix[-k]==sum(w*Q(a*k%d-((-a*k)%d),d) for d,a,w in [(3,1,1),(12,5,2)])
print("48 feasible weight lists, 47 wrong signs, periods 5 and 12 verified")
# All kernel vectors below are scaled by 2p.
prime=1000003
assert all(prime%k for k in range(2,1001))
def kernel(p,a):
    inv=pow(a,-1,p)
    return [2*((j*inv-1)%p)-(p-1) for j in range(p)]
def conv(u,v):
    n=len(u)
    return [sum(a*v[j-i] for i,a in enumerate(u))%prime for j in range(n)]
def add(v,rows):
    for k in range(len(v)):
        b=v[k]%prime
        if not b:continue
        if k not in rows:
            inv=pow(b,-1,prime)
            rows[k]=[x*inv%prime for x in v]
            return
        v=[(x-b*y)%prime for x,y in zip(v,rows[k])]
ranks=[0]*4
for q in range(2,33):
    bases=[{} for _ in ranks]
    for p in range(2,q+1):
        if q%p:continue
        for a in range(1,p):
            if gcd(a,p)>1:continue
            for b in sorted({1,p-1}):
                v=conv(kernel(p,a),kernel(p,b))
                for base in bases:
                    assert sum(v)%prime==0
                    add(v*(q//p),base)
                    v=conv(v,kernel(p,1))
    for i,base in enumerate(bases):
        assert len(base)==q-1
        ranks[i]+=len(base)
print("Sums of certified rational ranks",*ranks)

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
rows=[test(n,p) for p in range(2,11) for n in range(2,7)]
print("Isolated coefficients",sum(a for a,b in rows),"period-neutral groups",sum(b for a,b in rows))
