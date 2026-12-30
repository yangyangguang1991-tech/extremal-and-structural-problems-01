"""Three-colour recurrence and the translated joint count. Standard Python."""
from functools import lru_cache
from collections import Counter
from math import comb,isqrt
from itertools import product
# Values from Table 1, grouped by degree. The certificate uses one-based labels.
def polynomials(k):
    r=k*k;t=k*r
    return (1,2,k-1,k,k+1,k+2,2*k-1,2*k,3*k-2,r-2,r-1,r,r+k-2,r+k-1,r+k,r+k+1,r+2*k-2,r+2*k-1,r+2*k,2*r-2*k+1,2*r-1,2*r+k-2,t-r+1,t-k+1,t,t+k-1,t+r-2*k+1,t+r-k,t+r-1,t+2*r-3*k+1,t+2*r-2*k,t+2*r-k-1,t+2*r-2)
# A quartic identity is determined by five values.
P=list(zip(*(polynomials(k)for k in range(3,8))))
assert len(set(P))==33
for a in P:
    for x in [tuple(t-1 for t in a),tuple(t-b for t,b in zip(P[-1],a))]:
        while x:
            assert x[0]>=0
            x=tuple(b-a for a,b in zip(x,x[1:]))
E=[]
for i,a in enumerate(P):
    for j,b in enumerate(P):
        c=tuple(t+k*y for k,(t,y) in enumerate(zip(a,b),2))
        if c in P:E.append(tuple(sorted({i,j,P.index(c)})))
assert len(E)==144
nbr=[[]for x in P]
for e in set(E):
    for i in e:
        a=[v for v in e if v!=i]
        nbr[i].append((a[0],a[-1]))
def force(d,queue):
    while queue:
        i=queue.pop()
        c=d[i]
        for a,b in nbr[i]:
            if a==b or d[b]==c:j=a
            elif d[a]==c:j=b
            else:continue
            if d[j]&c:
                d[j]^=c
                if not d[j]:return None
                if d[j].bit_count()==1:queue.append(j)
    return bytes(d)
def kids(d,j):
    a=d[j]&-d[j];b=d[j]^a
    assert a and b and b.bit_count()==1
    out=[]
    for c in (a,b):
        t=bytearray(d);t[j]=c
        out.append(force(t,[j]))
    return out
def start(a,b):
    d=bytearray([7]*33);d[a]=1;d[b]=2
    return force(d,[a,b])
pre=iter([12,14,15,28,5,27,18,13,32,21,27,2,3,31,5,7,3,2,17,7,25,26,28,31,7,5,17,5,14,17,31,18,28,27,5,7,7,28,14,5,15,24,17,13,9,2])
def visit(s):
    if s is None:return 1,0
    (a,h),(b,k)=map(visit,kids(s,next(pre)-1))
    return a+b,1+max(h,k)
assert visit(start(0,3))==(47,7) and next(pre,None)==None
inf=1<<36
@lru_cache(None)
def search(s):
    if s is None:return 1,0,{0:1}
    opts=[kids(s,i) for i,d in enumerate(s)if d.bit_count()==2]
    opts.sort(key=lambda w:sum(0 if v is None else sum(e.bit_count() for e in v) for v in w))
    best=dep=inf;hist=Counter()
    for x,y in opts:
        if x is not None and y is None:x,y=y,x
        def omit(a,h,b,j):
            return a+b>best and 1+max(h,j)>=dep
        if omit(1+int(x!=None),int(x!=None),1+int(y!=None),int(y!=None)):continue
        a,h,c=search(x)
        if omit(a,h,1+int(y!=None),int(y!=None)):continue
        b,j,d=search(y)
        dep=min(dep,1+max(h,j))
        if a+b>best:continue
        if a+b<best:best=a+b;hist.clear()
        for p,u in c.items():
            for q,v in d.items():hist[1+max(p,q)]+=u*v
    return best,dep,dict(hist)
a,b,g=search(start(0,3))
assert (a,b)==(47,7) and g=={7:5909760000,8:203719968000,9:38531808000}
print('Depth histogram',sorted(g.items()),'total',sum(g.values()),flush=True)
solutions={}
for e in set(E):
    if len(e)==2:
        a,b,_=search(start(*e))
        if a<inf:solutions[tuple(i+1 for i in e)]=(a,b)
assert solutions=={(1,4):(47,7),(4,12):(47,7),(12,25):(48,8)}
print('Feasible starts',sorted(solutions.items()))
# Generate all joint numerators by replacing one linear factor per word weight.
def value(n,a,m):
    if not a:return 2000000
    w=1<<50;lo=hi=0
    p=[comb(n,i)*(m-a)**(n-i)*(2*a)**i for i in range(n+1)]
    for j in range(n+1):
        assert sum(p)==(m+a)**(n-j)*(2*m-a)**j
        roots=sum(isqrt(x*y*w*w) for x,y in zip(p,p[1:]))
        lo+=roots*comb(n,j);hi+=(roots+n)*comb(n,j)
        if j<n:
            out=[];u=0
            for v in p:
                t,r=divmod(v-2*a*u,m-a)
                assert not r
                out.append(a*t+2*(m-a)*u)
                u=t
            assert u==0
            p=out
    den=w*(3*m)**n
    def rnd(h):return (4000000*(den-h)+den)//(2*den)
    assert rnd(lo)==rnd(hi)
    return rnd(lo)
for n in (1,8,32,128,256):
    print(n,[value(n,a,m)for a,m in [(0,1),(1,100),(1,10),(1,2)]])
