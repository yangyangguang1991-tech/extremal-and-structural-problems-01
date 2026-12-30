"""An independent Python enumeration with translation bitsets and grouped projections."""
from itertools import combinations, permutations
from collections import Counter,defaultdict
from functools import reduce
from operator import or_
wt=int.bit_count
def small(A=(),start=1):
    if A:
        rows=[[x>>i&1 for i in range(5)] for x in A]
        # Division-free row elimination over the integers.
        for k in range(len(A)):
            p=next(j for j,x in enumerate(rows[k]) if x)
            for j in range(k+1,len(A)):
                rows[j]=[x*rows[k][p]-y*rows[j][p] for x,y in zip(rows[j],rows[k])]
        yield 1
    for x in range(start,32):
        if wt(x)>=2 and all(wt(x^y)>=3 for y in A):
            yield from small(A+(x,),x+1)
assert sum(small())==426
W=range(128)
acts=[]
for perm in permutations(range(7)):
    f=[0]
    for j in perm:f+=[x+(1<<j) for x in f]
    acts.append(bytes(f)+bytes(range(128,256)))
ways=defaultdict(list)
for f in acts:
    for x in W:ways[x,f[x]].append(f)
def profiles(C):
    return {x:bytes(sorted(wt(x^y) for y in C)) for x in C}
def matches(C,P,B,Q):
    i,j=sorted(B,key=lambda x:(list(Q.values()).count(Q[x]),x))[:2]
    base=set(x^i for x in B)
    for x in C:
        if P[x]!=Q[i]:continue
        a=bytes(z^x for z in C)
        for y in C:
            if P[y]==Q[j] and wt(i^j)==wt(x^y):
                for f in ways[x^y,i^j]:
                    if all(z in base for z in a.translate(f)):return True
    return False
def necessary(C,slice7=False):
    # A unique term in an off-diagonal sum requires the whole subcube.
    groups=Counter()
    for x,y in combinations(C,2):
        D=x^y
        if wt(D)>4 or (slice7 and wt(D)!=3):continue
        branches=[0] if wt(D)==4 or slice7 else [1<<j for j in range(8) if not D>>j&1]
        for e in branches:
            L=D+e
            groups[D,e,min(x&L,y&L)]+=1
    proj={}
    for (D,e,a),n in groups.items():
        if n>1:continue
        key=D,e,e&a
        if key not in proj:proj[key]=len({z&D for z in C if z&e==e&a})
        if proj[key]!=1<<wt(D):return False
    return True
F=[(0,)]
kept=[]
for n in range(2,17):
    pool=defaultdict(list)
    for A in F:
        for x in W:
            if any(wt(x^y)<3 for y in A):continue
            B=tuple(sorted(A+(x,)))
            Q=profiles(B)
            bucket=pool[tuple(sorted(Q.values()))]
            if not any(matches(B,Q,C,P) for C,P in bucket):
                bucket.append((B,Q))
    F=[C for bucket in pool.values() for C,P in bucket]
    if n>=7:
        ok=list(filter(lambda A:necessary(A,True),F))
        print(n,len(F),len(ok))
        kept+=ok
# Translate the entire forbidden set for each word of the right slice.
bans={}
for A in kept:
    banned={x for x in W if any(wt(x^y)<=1 for y in A)}
    bans[A]=[sum(1<<(x^y) for y in banned) for x in W]
def stats(A):
    h=a=b=0
    for T in range(256):
        if wt(T)!=5:continue
        masks=defaultdict(list)
        for x in A:masks[x&~T].append(x)
        if any(reduce(or_,(x^g[0] for x in g))==T for g in masks.values()):h+=1
        dif=set(masks[0])-{0}
        if (255^T) in A and len(dif)==1 and wt(next(iter(dif)))<5:a+=1
        free=T&~reduce(or_,dif,0)
        cols=[sum(((x>>j)&1)<<i for i,x in enumerate(A)) for j in range(8) if free>>j&1]
        if len(set(cols))<len(cols):b+=1
    return h,a,b
shapes=joins=passed=0
out=Counter()
for B in kept:
    seen=set()
    for f in acts:
        C=bytes(B).translate(f)
        m=frozenset(C)
        if m in seen:continue
        seen.update(frozenset(x^y for y in C) for x in C)
        shapes+=1
        for A in kept:
            if len(A)>len(B) or len(A)+len(B)>28:continue
            allow=(1<<128)-1
            for y in C:
                allow&=~bans[A][y]
                if not allow:break
            while allow:
                bit=allow&-allow
                allow-=bit
                t=bit.bit_length()-1
                joins+=1
                R=A+tuple(128+(x^t) for x in C)
                if not necessary(R):continue
                passed+=1
                d=min(wt(x^y) for x,y in combinations(R,2))
                if d!=3:
                    out[d,len(R)]+=1
                    continue
                assert len(R)==16 and {x^y for x in R for y in R}==set(R)
                h,a,b=stats(R)
                if reduce(or_,R)==255:
                    assert h<=10 and max(a,b)>=3
                    out[d,h,a,b]+=1
                else:out[d,h]+=1
print(shapes,joins,passed,sorted(out.items()))
assert (shapes,joins,passed)==(16530,80406,321)
