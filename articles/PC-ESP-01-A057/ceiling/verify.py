"""Transpose the averaging operation onto the 70 columns and use exact fractions."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from math import prod, factorial
from collections import Counter, defaultdict
import json, sys

if not __debug__:
    raise RuntimeError('Enable assertions')
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
top = json.loads((root/'187-dual.json').read_bytes())
pairs = json.loads((root/'187-pairs.json').read_bytes())
indices = range(8)
sets = list(combinations(indices, 4))
planes = {s for s in sets if (s[0]^s[1])==(s[2]^s[3])}
assert len(planes)==14
rows={}
for k,letter in [(5,'F'), (3,'T'), (6,'H')]:
    for v in combinations(indices,k):
        for a in (v if k==6 else [None]):
            mask=sum(2**i for i in v)
            tag=letter+str(mask)+('' if a is None else '.'+str(a))
            covered={s for s in sets if (set(v)<=set(s) if k==3 else
                      set(s)<=set(v) and (a is None or a in s))}
            rhs=1+(k==6)
            assert len(planes&covered)==rhs
            rows[tag]=(covered,rhs)
assert len(rows)==280
word=lambda w:''.join(str(i) for i in sorted(w))
def poly(factors):
    out=Counter()
    for tup in product(*factors):
        out[word(v for v,c in tup)] += prod(c for v,c in tup)
    return out
coeff={s:poly([[(i,1) for i in range(u+1,9)] for u in s]) for s in sets}
assert all(p['1277']==p['2277'] for p in coeff.values())
Z=[(i,1) for i in (6,7,8)]
mult=poly([[(7,4),(8,6)],Z,Z,Z])+poly([[(1,1),(2,2),(3,2)],[(7,1),(8,3)],Z,Z])
eps={'1277':2,'1367':1,'1377':2,'2277':4,'2377':2}
assert len(mult)==41 and not mult.keys()&eps.keys()
def check(key, cert, target):
    cuts=set(map(int,key.replace('_','')))
    blocks=defaultdict(set)
    for s in sets:
        blocks[tuple(sum(i<j for i in s) for j in cuts)].add(s)
    rhs=0
    den, terms=cert
    assert int(den)>0
    left={s:0 for s in sets}
    for tag,num in terms:
        assert int(num)>0
        group,b=rows[tag]
        w=F(int(num),int(den))
        rhs+=b*w
        for block in blocks.values():
            x=w*len(block&group)/len(block)
            for s in block:left[s]+=x
    assert rhs==sum(target[s] for s in planes)
    for s in sets:
        assert left[s]>=target[s] and (s not in planes or left[s]==target[s]),(key,s)
for w in combinations_with_replacement(range(1,9),4):
    g=word(w)
    d=prod(factorial(x) for x in Counter(w).values())
    check(g,top['quartic'][g],{s:2*d*coeff[s][g]+eps.get(g,0) for s in sets})
for w in combinations_with_replacement(range(1,8),3):
    g=word(w)
    den=prod(min(i,8-i) for i in w)
    a=9 if g in ('166','167') else 7
    check(g,top['cubic'][g],{s:a*den-7*prod(2*sum(j<i for j in s)-i for i in w) for s in sets})
for g,m in mult.items():
    for e in ('1277','1367','1377','2377'):
        key=e+'_'+g
        check(key,pairs[key],{s:2*coeff[s][g]+m*coeff[s][e] for s in sets})
assert (len(top['quartic']),len(top['cubic']),len(pairs))==(330,84,164)
print('578 rational dual checks, 40460 inequalities, 8092 tight coordinates')
# Test the stated parameter and a rational strengthening.
def sign(C, n, a, b):
    def mul(*f):
        p=[1]
        for v in f:
            z=[0]*(len(p)+len(v)-1)
            for j,x in enumerate(p):
                for k,y in enumerate(v):z[j+k]+=x*y
            p=z
        return p
    def add(*terms):
        return [sum(vals) for vals in zip(*terms)]
    d=[n,n]
    t=[a,b]
    u=[n-a,n-b]
    f=add(mul([3],d,d),mul([-2],t,u))
    g=add(mul([C],u),mul([-1],d))
    z=add(mul([C],f,f,d),mul([-1],t,u,u,g,g))
    assert len(z)==6 and all(i>0 for i in z),z
    print(C,n,a,b,'positive coefficients',len(z))

N=10**18
split=227589174381479978
lo=F(89152407365742,10**12)
hi=F(89152407365743,10**12)
sign(lo,N,0,split)
sign(lo,N,split,N)
t=F(split,N)
assert hi*(1-t)>1
P=hi*(3-2*t+2*t**2)**2-t*(1-t)**2*(hi*(1-t)-1)**2
assert P<0
print('Upper test strictly negative')
