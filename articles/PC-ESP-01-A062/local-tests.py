"""Verify the rational dual inequalities directly. Python 3.10+, no solver."""
import json, os, zipfile
from collections import Counter
from functools import lru_cache
from itertools import combinations, product, permutations
from math import comb, prod
from pathlib import Path
article = 62
if not __debug__:raise RuntimeError('Assertions must be enabled')
def load(name):
    file = name+'.json'
    source = os.environ.get('ESP_REPOSITORY')
    if source:
        with zipfile.ZipFile(source) as repo:
            raw=repo.read('articles/PC-ESP-01-A%03d/code/'%article+file)
    else:
        raw=(Path(__file__).resolve().parent/'code'/file).read_bytes()
    return json.loads(raw.decode('utf-8-sig'))
I=tuple(range(8))
full=255
def mask(d):return sum(1<<int(i) for i in d)
def tags(s):return [mask(w) for w in s.split()]
A=[a for a in range(256) if a.bit_count()==4]
pairs=tags("0123 0145 0167 0246 0257 0347 0356")
planes=set(pairs+[full^i for i in pairs])
def allproducts(x):
    return {a:prod(x[i] for i in I if a>>i&1) for a in A}
def rows(X,knots,m=2,H=1):
    # Linear functionals in a fixed order. Cost, then interval budget and 70 columns.
    B=m*m*H*(7*sum(X[a]*X[a] for a in planes)+56*X[15]*X[240])
    yield B
    for l,r in zip(knots,knots[1:]):
        yield 4*H*l*r
        for a in A:yield H*(4*m*(l+r)*X[a]+3*m*m*X[a]*X[a])
def mid(X,seq):
    k=[0]
    prev=0
    for a in seq:
        p=X[a]+X[full^a]
        k.extend([prev+p,2*p])
        prev=p
    return k
@lru_cache(None)
def row(name):
    c=name[0]
    if c in 'TF':
        t=mask(name[1:])
        assert t.bit_count()==3 and t<256 and len(name)==4
        return 1,[i for i,a in enumerate(A) if (t&a)==(t if c=='T' else 0)]
    if c=='H':
        sub,j=name[1:].split('.')
        t=mask(sub)
        r=1<<int(j)
        assert t.bit_count()==6 and t<256 and len(sub)==6 and t&r
        return 2,[i for i,a in enumerate(A) if a&t==a and a&r]
    if c=='S':
        j,u=map(int,name[1:].split('.'))
        assert 0<=u<16 and j>=0
        return -1-j,[i for i,a in enumerate(A) if (a>>(u%8))&1==int(u<8)]
    raise ValueError(name)
def verify(cert,target,swap=False,rotation=False,extra=False):
    denom,terms=cert
    denom=int(denom)
    n=(len(target)-1)//71
    assert denom>0 and len(target)==1+71*n
    common=[0]*70
    sites=[[0]*70 for _ in range(n)]
    budget=[0]*n
    cost=0
    for name,num in terms:
        p=int(num)
        assert p>0
        if name=='Q':
            assert rotation
            budget[-1]+=p
            for i,a in enumerate(A):sites[-1][i]+=p*((a&7==7)+2*(a==23))
            continue
        w,cols=row(name)
        if w>0:cost+=w*p
        else:budget[-1-w]+=p
        v=common if w>0 else sites[-1-w]
        for i in cols:v[i]+=p
    excess=cost-target[0]*denom
    assert excess>=0 if extra else excess==0,(cost,target[0],denom)
    for j,s in enumerate(sites):
        lo=2+71*j
        assert budget[j]<=denom*target[lo-1],(j,budget[j],denom*target[lo-1])
        w=target[lo:lo+70]
        if swap:
            for orbit in orbits:
                assert all(w[i]==w[orbit[0]] for i in orbit)
                assert sum(common[i]+s[i] for i in orbit)>=len(orbit)*denom*w[orbit[0]]
        else:
            for i,r in enumerate(w):assert common[i]+s[i]>=denom*r,(j,A[i],common[i]+s[i],denom*r)
        if rotation:
            for i,a in enumerate(A):
                if a&24==8:assert w[i]==w[A.index(a^24)]
    return excess,denom
def reduce_target(v):
    return [x-(14 if i==0 else int((i-1)%71!=0)) for i,x in enumerate(v)]
def digit(v,i):return [(x>>(160*i))%base for x in v]
base=1<<160
from fractions import Fraction as F
data=load('194-dual')
assert len(data)==15
for j,(a,b,order) in enumerate([(0,12,'6542310'),(12,18,'6542310'),(18,20,'5642310'),(20,21,'5462310'),(21,24,'4562310')]):
    X=allproducts([8-i for i in range(7)]+[1])
    X={t:p*((a+base*b)if t&128 else 12*(1+base)) for t,p in X.items()}
    w=list(rows(X,mid(X,[pairs[int(i)] for i in order])))
    assert max(w)<base**3
    for d in range(3):
        v=digit(w,d)
        verify(data[3*j+d],reduce_target(v) if d==2 else v)
for p in (F(1,2),F(1),F(2)):
    x=[8-i for i in range(7)]+[p]
    X=allproducts(x)
    y=7*sum(t**4 for t in x)**2-6*sum(t**8 for t in x)+168*sum(X[a]**2 for a in planes)+1344*prod(x)
    print(p,y/sum(t*t for t in x)**4)
