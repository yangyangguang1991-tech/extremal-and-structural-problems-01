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
    D=p-1
    m=(n+1)*p
    @lru_cache(None)
    def block(i,a,b,mode):
        assert i+a+b+int(mode!=0)==n-1
        axes=[1]*a+[D]*b+([mode] if mode else [])
        cs=series(D,m*D,axes)
        seq=[sum(cs[q]*(k+1+q)**i for q in range(D*k,-1,-p)) for k in range(m)]
        terms=Counter({(a+1,b):1})
        if mode=="third":terms=Counter({(a+2,b):3,(a+1,b):-2})
        if mode=="signed":terms=Counter({(a+1,b+1):2,(a+1,b):-1})
        rows=Counter()
        for j in range(i+1):
            more=Counter()
            for (u,v),c in terms.items():
                for l in range(v+1):
                    rows[i-j,u+l]+=comb(i,j)*c*comb(v,l)*(-1)**l
                more[u,v]+=(1-u-v*D)*c
                more[u+1,v]+=u*c
                more[u,v+1]+=D*v*c
            terms=more
        return seq,rows
    largest=0
    for i in range(n):
        for neutral in range(1+int(i<n-1)):
            aseq=[0]*m
            poly=Counter()
            number=0
            def put(j,a,b,mode,count):
                nonlocal number
                assert count>0
                number+=count
                f,g=block(j,a,b,mode)
                for k,v in enumerate(f):aseq[k]+=count*v
                for key,v in g.items():poly[key]+=count*v
            put(i,n-1-i,0,0,1)
            for j in range(i-1+neutral,-1,-1):
                for a in range(n-j):
                    b=n-1-j-a
                    x=-poly[j,a+1]
                    if x>0:put(j,a,b,0,x)
                    if x<0:
                        assert a+b>0
                        l=1 if a else 0
                        put(j,a-l,b+l-1,"third",-x)
                        put(j,a-l,b+l-1,"signed",-(1+l)*x)
                assert all(not val for (h,r),val in poly.items() if h==j)
            assert {k:v for k,v in poly.items() if v}==({} if neutral else {(i,n-i):1})
            check(n,p,None if neutral else i,aseq)
            largest=max(largest,number)
    return n,n-1,largest
rows=[test(n,p) for p in range(2,12) for n in range(2,8)]
print("Active groups",sum(a for a,b,c in rows),"neutral groups",sum(b for a,b,c in rows))
print("Maximum cap multiplicity sum in this grid",max(c for a,b,c in rows))
