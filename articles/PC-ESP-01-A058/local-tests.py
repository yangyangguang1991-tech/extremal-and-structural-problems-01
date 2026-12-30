"""Reconstruct the rational witnesses independently, using permutation generators."""
from collections import Counter
from fractions import Fraction as F
from math import prod, factorial
from pathlib import Path
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import reduce, lru_cache
from operator import xor
import json

def require(ok):
    if not ok:raise ArithmeticError("certificate check failed")
def words(X,r):
    return {''.join(map(str,j)) for j in combinations_with_replacement(X,r)}
def word(w):
    return ''.join(map(str,sorted(w)))
A=list(combinations(range(8),4))
planes=[i for i,a in enumerate(A) if reduce(xor,a)==0]
require(len(planes)==14)
def poly(a):
    counts=Counter()
    for w in product(*(range(i+1,9) for i in a)):
        counts[word(w)]+=1
    return counts
rows=list(map(poly,A))
def v(w):return [r[w] for r in rows]
def mix(a,u,b,v):return [a*x+b*y for x,y in zip(u,v)]

@lru_cache(None)
def row(name):
    digits=name[1:].split('.')
    mask=int(digits[0])
    R={i for i in range(8) if (mask>>i)&1}
    require(mask<256)
    if name[0]=='T' and len(R)==3 and len(digits)==1:
        return [i for i,x in enumerate(A) if R.issubset(x)],1
    if name[0]=='F' and len(R)==5 and len(digits)==1:
        return [i for i,x in enumerate(A) if R.issuperset(x)],1
    require(name[0]=='H' and len(R)==6 and len(digits)==2 and int(digits[1]) in R)
    return [i for i,x in enumerate(A) if R.issuperset(x) and int(digits[1]) in x],2

@lru_cache(None)
def orbit(name,cuts):
    pool={name}
    stack=[name]
    while stack:
        tag=stack.pop()
        s=tag[1:].split('.')
        k=int(s[0])
        for j in range(7):
            if j+1 in cuts:continue
            f=k if ((k>>j)^(k>>(j+1)))&1==0 else k^(3<<j)
            new=tag[0]+str(f)
            if len(s)>1:
                label=int(s[1])
                if label in (j,j+1):label=2*j+1-label
                new+='.'+str(label)
            if new not in pool:
                stack.append(new)
                pool.add(new)
    return tuple(pool)

def verify(cert,w,target):
    den,data=cert
    den=int(den)
    require(den>0)
    cuts=frozenset(int(j) for j in w if j!='_')
    lhs=[F() for _ in A]
    rhs=F()
    for tag,num in data:
        group=orbit(tag,cuts)
        wt=F(int(num),den*len(group))
        require(wt>=0)
        for r in group:
            hits,b=row(r)
            for i in hits:lhs[i]+=wt
            rhs+=b*wt
    require(rhs==sum(target[j] for j in planes))
    require(all(lhs[i]>=target[i] for i in range(70)))
    require(all(lhs[i]==target[i] for i in planes))

def check_files():
    root=Path(__file__).resolve().parent/'code'
    one=json.loads((root/'187-dual.json').read_text('utf-8-sig'))
    two=json.loads((root/'187-pairs.json').read_text('utf-8-sig'))
    require(set(one['quartic'])==words(range(1,9),4))
    require(set(one['cubic'])==words(range(1,8),3))
    fix={'1277':2,'1367':1,'1377':2,'2277':4,'2377':2}
    for w,cert in one['quartic'].items():
        d=prod(factorial(j) for j in Counter(w).values())
        verify(cert,w,[2*d*x+fix.get(w,0) for x in v(w)])
    require(v('1277')==v('2277'))
    for w,cert in one['cubic'].items():
        alpha=9 if w in ('166','167') else 7
        u=list(map(int,w))
        t=[alpha*prod(min(i,8-i) for i in u)-7*prod(sum(1 if j in a else -1 for j in range(i)) for i in u) for a in A]
        verify(cert,w,t)
    m=Counter()
    for j,c in [(7,4),(8,6)]:
        for u in product((6,7,8),repeat=3):m[word((j,)+u)]+=c
    for i,c in [(1,1),(2,2),(3,2)]:
        for j,d in [(7,1),(8,3)]:
            for u in product((6,7,8),repeat=2):m[word((i,j)+u)]+=c*d
    require(len(m)==41 and not (set(m)&set(fix)))
    require(set(two)=={j+'_'+g for j in fix if j!='2277' for g in m})
    for w,cert in two.items():
        j,g=w.split('_')
        verify(cert,w,mix(2,v(g),m[g],v(j)))
    print("Verified",len(one['quartic']),len(one['cubic']),len(two),"rational witnesses")

def test_bounds():
    # Six distinct evaluations determine each polynomial of degree at most five.
    for a,b,values in [(0,5,[4128059232,10318976800,8667046080,2481717260,36009820,5667947]),
                       (5,22,[5667947,2261446,27631138436,28646942632,16387144224,4128059232])]:
        for i in range(7):
            s=22*(i+1)
            t=F(a+b*i,s)
            P=89*(3-2*t+2*t*t)**2-t*(1-t)**2*(88-89*t)**2
            require(P*s**5==sum(c*i**j for j,c in enumerate(values)))
    print("Two degree-five expansions passed.")
    L=F(4001,4000)
    loss=lambda x:F(142,189)*x**3+F(19,105)*x**5/(1-2*x*x/21)
    require(loss(F(1))==1-F(46,945))
    require(loss(L)<F(953,1000))
    require(F(202,100)*F(273,100)*30/4000<F(42,1000))
    def exp_prefix(x):
        return sum(x**i/factorial(i) for i in range(21))
    require(exp_prefix(F(2))+F(2)**21/factorial(21)*F(11,10)<F(7391,1000)<exp_prefix(2*L))
    weights=list(range(17,9,-1))
    base=7*sum(y**4 for y in weights)**2-6*sum(y**8 for y in weights)+1344*prod(weights)
    val=F(base+168*sum(prod(weights[j]**2 for j in A[i]) for i in planes),sum(v*v for v in weights)**4)
    require(val==F(1975422437,2197265625))
    print("Sample purity",val,"and logarithmic constants passed.")

def check_colorings():
    systems=Counter()
    color={}
    for p in permutations(range(8)):
        T=tuple(j for j,S in enumerate(A) if reduce(xor,(p[i] for i in S))==0)
        systems[T]+=1
        if list(T)==planes:color[p]=True
    require(len(systems)==30 and set(systems.values())=={1344})
    small=words(range(1,9),4)
    allv={j:v(j) for j in small}
    good=0
    for S in systems:
        for w,a in allv.items():
            m=sum(a[i] for i in planes)-sum(a[i] for i in S)
            require(m>=0)
            good+=m>0
    require(good==2360)
    print("Plane systems",len(systems),"nonzero coefficient differences",good)
    # Enumerate assignments of ordered color classes. A permutation of the physical
    # labels preserves the color list exactly when its preimages have the same color.
    checks=0
    for mask in range(128):
        labels=[(mask&((1<<i)-1)).bit_count() for i in range(8)]
        target=Counter(tuple(labels[i] for i in A[j]) for j in planes)
        matching={S for S in systems if Counter(tuple(labels[i] for i in A[j]) for j in S)==target}
        reached=set()
        blocks=[tuple(i for i in range(8) if labels[i]==c) for c in sorted(set(labels))]
        for parts in product(*(permutations(g) for g in blocks)):
            u=sum(parts,())
            reached.add(tuple(j for j,S in enumerate(A) if reduce(xor,(u[i] for i in S))==0))
        require(matching==reached)
        checks+=len(systems)
    print("Complete comparisons for tied colors",checks)

if __name__=="__main__":
    check_files()
    test_bounds()
    check_colorings()
