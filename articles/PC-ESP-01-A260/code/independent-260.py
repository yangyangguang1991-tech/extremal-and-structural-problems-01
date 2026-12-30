"""Dual facets as sets. Test cubes by pairing disjoint facets, independently of graph distance."""
from itertools import combinations,product
from collections import Counter,defaultdict
from math import prod,factorial,comb
seed=90215
def pick(n):
    global seed
    seed=(1664525*seed+1013904223)%2**32
    return seed%n
def start(ds):
    a=0
    groups=[]
    for d in ds:
        T=set(range(a,a+d+1))
        groups.append([T-{i} for i in sorted(T)])
        a+=d+1
    return [frozenset.union(frozenset(),*p) for p in product(*groups)]
def cut(A,R):
    new=1+max(map(max,A))
    return [x for v in A for x in ([(v-{i})|{new} for i in sorted(R)] if R<=v else [v])]
stats=Counter()
def check(A,flag=False):
    D=defaultdict(list)
    d=len(A[0])
    assert len(set(A))==len(A)
    for v in A:
        for l in range(d+1):
            for I in combinations(v,l):D[frozenset(I)].append(v)
    O={}
    L=0
    for v in A:
        for i in v:
            e=D[v-{i}]
            assert len(e)==2
            O[v,i]=next(iter((e[0]|e[1])-v))
        L=max(L,max(Counter(O[v,i] for i in v).values()))
    f=Counter()
    charges=Counter()
    bads=Counter()
    for T,V in D.items():
        k=d-len(T)
        N=frozenset.union(*V)-T
        # A cubical face has k disjoint pairs. All 2^k choices then occur.
        cube=len(N)==2*k and len(V)==2**k and all(sum(T|{i,j} not in D for j in N)==1 for i in N)
        if cube:stats["cubes"]+=1
        f[k]+=1
        scale=factorial(2*k)
        lhs=rhs=0
        for v in V:
            S=v-T
            g=Counter(O[v,i] for i in S)
            den=prod(x+1 for x in g.values())
            assert scale%den==0
            w=scale//den
            lhs+=w
            defect=k-len(g)
            assert len(N)>=2*k-defect
            bad=len(N)==2*k and not cube and not defect
            if bad:
                i=next(i for i in sorted(S) if T|{i,O[v,i]} in D)
                U=T|{i}
                assert (frozenset.union(*D[U])-v)-{O[v,j] for j in S-{i}}=={O[v,i]}
                charges[v,U]+=1
                assert charges[v,U]<=L
                stats["exceptions"]+=1
                bads[k]+=1
            rhs+=2*defect*w+bad*(scale//(2**k))
            if flag:assert cube==all(len(D[v-{i,j}])==4 for i,j in combinations(S,2))
        assert lhs>=scale and rhs>=scale*(2*k+1-len(N)-cube)
        stats["faces"]+=1
        stats["incidences"]+=len(V)
    for j in range(1,d+1):
        assert 2*j*f[j]>=(d-2*j+2)*f[j-1] and bads[j]<=L*comb(d,j-1)*len(A)
    if flag:assert L==1
    stats["flag"]+=flag
    stats["examples"]+=1
check(cut(start([2,1]),{0,1,3}))
for d in range(2,8):
    for z in range(19):
        flag=z<5
        dim=[]
        while sum(dim)<d:dim.append(1 if flag else 1+pick(d-sum(dim)))
        V=start(dim)
        check(V,flag)
        for _ in range(5):
            w=sorted(V[pick(len(V))])
            R={w.pop(pick(len(w))) for _ in range(2 if flag else 2+pick(d-1))}
            V=cut(V,R)
            check(V,flag)
    print(d,dict(stats))
assert stats==dict(examples=685,faces=342887,incidences=2192860,exceptions=19175,flag=180,cubes=230181)
