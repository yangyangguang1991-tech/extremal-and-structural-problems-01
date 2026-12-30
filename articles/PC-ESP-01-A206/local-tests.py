"""Independent exercises of the lower bound and the two small first-class reductions."""
from itertools import combinations,permutations,product
from collections import Counter
if not __debug__:raise RuntimeError("Run with assertions enabled")
def same(a,b):
    return tuple(i for i in range(len(a))if a[i]==b[i])
def name(col):
    d={}
    return tuple(d.setdefault(a,len(d))for a in col)
def classes(n):
    pairs=list(combinations(range(n),2))
    cells=sorted({name(x)for x in product(range(3),repeat=n)if max(Counter(x).values())<=3 and (n==5 or max(Counter(x).values())==2)})
    masks=[sum(1<<i for i,(a,b)in enumerate(pairs) if x[a]==x[b])for x in cells]
    full=(1<<len(pairs))-1
    candidates=[]
    def search(lo,one,two,used):
        h=8-len(used)
        if h==0:
            if n==5 and two!=full:return
            tab=list(zip(*(cells[t]for t in used)))
            if n==5 and len({same(tab[u],tab[v])for u,v in pairs})<10:return
            candidates.append(used)
            return
        if two.bit_count()+one.bit_count()+h*(n-3)>2*len(pairs):return
        if n==5 and one.bit_count()+two.bit_count()+4*h<20:return
        for j in range(lo,len(cells)):
            m=masks[j]
            if m&two:continue
            search(j,one|m,two|(one&m),used+(j,))
    search(0,0,0,())
    ind={x:i for i,x in enumerate(cells)}
    seen=set()
    reduced=[]
    for A in candidates:
        if A in seen:continue
        reduced.append(list(zip(*(cells[t]for t in A))))
        for p in permutations(range(n)):
            seen.add(tuple(sorted(ind[name([cells[t][i]for i in p])]for t in A)))
    assert seen==set(candidates)
    print(n,'labeled',len(candidates),'orbits',len(reduced))
    if n==6:assert len(candidates)==1035 and len(reduced)==11
    else:
        assert len(reduced)==2
        for A in reduced:
            assert all(any(len(same(x,y))not in (0,3)for y in A) for x in product(range(3),repeat=8))
def lower():
    entries=[(x,1) for x in range(7)]+[(1,0)]
    words={tuple(pow(u*x+v*y,3,7)for x,y in entries)for u,v in product(range(7),repeat=2)if (u,v)!=(0,0)}
    h=Counter(same(x,y)for x,y in combinations(words,2))
    assert len(words)==16 and set(h)==set(combinations(range(8),3))|{(i,)for i in range(8)}
    assert Counter(h.values())==Counter({2:56,1:8})
    print('Pair frequencies',sorted(Counter(h.values()).items()))
lower()
classes(5)
classes(6)
print('All boundary checks passed.')
