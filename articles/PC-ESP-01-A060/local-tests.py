"""Verify the rational dual inequalities directly. Python 3.10+, no solver."""
import json, os, zipfile
from collections import Counter
from functools import lru_cache
from itertools import combinations, product, permutations
from math import comb, prod
from pathlib import Path
article = 60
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
class Poly(dict):
    def __add__(self,y):
        if type(y)==int:y=Poly({(0,0,0):y})
        r=Poly(self)
        for k,v in y.items():r[k]=r.get(k,0)+v
        return r
    __radd__=__add__
    def __mul__(self,y):
        if type(y)==int:return Poly({k:v*y for k,v in self.items()})
        r=Poly()
        for (a,b,c),u in self.items():
            for (x,Y,z),v in y.items():
                key=a+x,b+Y,c+z
                r[key]=r.get(key,0)+u*v
        return r
    __rmul__=__mul__
def mono(a,b,c):return Poly({(a,b,c):1})
one=mono(0,0,0)
h,k,s=mono(1,0,0),mono(0,1,0),mono(0,0,1)
def plan(target):
    bank={}
    ids=[]
    for p in target:
        key=tuple(sorted((z,v)for z,v in p.items() if v))
        if key not in bank:bank[key]=len(bank)
        ids.append(bank[key])
    def take(abc):
        a,b,c=abc
        vals=[0]*len(bank)
        coef={}
        for seq,i in bank.items():
            val=0
            for z,v in seq:
                if z not in coef:coef[z]=comb(z[0],a)*comb(z[1],b)*comb(z[2],c)
                val+=v*coef[z]
            vals[i]=val
        return [vals[j] for j in ids]
    return take
def sweep(name,certs,x,H,seq,top,swap=False):
    assert len(certs)==prod(n+1 for n in top)
    X=allproducts(x)
    U=list(rows(X,mid(X,tags(seq)),2,H))
    assert all(all(v<=n for v,n in zip(z,top)) for p in U for z in p if p[z])
    fun=plan(U)
    for idx,sol in zip(product(*(range(n+1) for n in top)),certs):
        verify(sol,fun(idx),swap=swap)
    print(name,len(certs),'systems',len(certs)*((len(U)-1)//71),'budgets')
D=load('190-dual')
sets={}
for i,a in enumerate(A):sets.setdefault(tuple((a>>(2*j)&3).bit_count() for j in range(4)),[]).append(i)
orbits=list(sets.values())
assert len(orbits)==19
for label,x,H,top in [
 ('L',[h*k*s*s,k*s,s,one],h*h*k,(6,9,12)),
 ('R',[h*k*s*s,h*k*s,h*s,one],k,(8,9,12))]:
    sweep(label,D[label],[a for a in x for _ in range(2)],H,'0246 0167 0145 0123',top,True)
from fractions import Fraction
a=[14,12,9,2]
z=7*sum(t**4 for t in a)**2-6*sum(t**8 for t in a)+168*prod(a)**2
print(Fraction(z,sum(t*t for t in a)**4))
