"""Terminal classes by repeated reachability. Enumerate ternary faces by their vertices."""
from itertools import product
from collections import Counter
def audit(r,blocks):
    d=r+len(blocks)
    old=set(range(r))
    def core(word):
        G=[]
        for i,b in enumerate(word):
            adj={(i-1)%r,(i+1)%r}
            V=old-{i}-adj if b else adj
            for t,(part,c) in enumerate(blocks):
                if i in part and b!=((c>>part.index(i))&1):V.add(r+t)
            G.append(V)
        def after(j):
            seen=set()
            work=[j]
            while work:
                i=work.pop()
                if i not in seen:
                    seen.add(i)
                    if i<r:work.extend(G[i]-seen)
            return seen
        common=set.intersection(*(after(i) for i in range(r)))
        assert common and len(old-common)<=1
        return common,G
    H=Counter()
    atoms={}
    for word in product(range(2),repeat=r):
        C,G=core(word)
        if d==24:
            # Count by the subset of accessible auxiliary states.
            m=len(C)-r+len(old-C)
            free=2**(12-m)
            if old-C:
                # All reachable auxiliary choices must avoid the missing primary.
                assert m>=1
                miss=next(iter(old-C))
                assert all(miss not in G[i] for i in old&C)
                H[d-len(C)]+=free
                H[0]+=4096-free
                # Once all primary states are present, which auxiliaries remain absent?
                absent=set(range(d))-old-set.union(*G)
                if absent:
                    H[0]-=4096-free
                    H[len(absent)]+=4096-free
            else:H[d-len(C)]+=4096
            continue
        for w in product(range(2),repeat=d-r):
            graph=G+[(old-{0,1} if b else {0,1}) for b in w]
            reachable=[]
            for i in range(d):
                R={i}
                while True:
                    T=R.union(*(graph[j] for j in R))
                    if R==T:break
                    R=T
                reachable.append(R)
            common=set.intersection(*reachable)
            assert common
            H[d-len(common)]+=1
            atoms[word+w]=frozenset((i,(word+w)[i]) for i in common)
    print(d,sorted(H.items()))
    if d==24:
        assert H==dict(enumerate([7077864,7077912,2359296,262144]))
        assert sum(v//2**k for k,v in H.items())==11239412
        return
    seen=set()
    F=[0]*(d+1)
    U=[0]*(d+1)
    triangles=0
    for pattern in product(range(3),repeat=d):
        pts={atoms[x] for x in product(*[(a,) if a<2 else (0,1) for a in pattern])}
        support=frozenset.union(*pts)
        if support in seen:continue
        seen.add(support)
        variable={i for i,b in support if (i,1-b) in support}
        t=len(variable)
        F[t]+=1
        unstable=variable-set.intersection(*[{i for i,b in pt} for pt in pts])
        U[t]=max(U[t],len(unstable))
        if t==2:
            assert len(pts) in (3,4)
            triangles+=len(pts)==3
    print(F,U,triangles)
    if r==5:assert (F,U,triangles)==([119,437,670,560,280,84,14,1],[0,0,1,1,2,3,4,7],50)
    else:assert (F,U,triangles)==([1791,10131,25958,39801,40568,28841,14588,5250,1318,220,22,1],[0,0,1,1,2,3,4,5,6,7,8,11],810)
audit(5,[(list(range(5)),c) for c in (0,31)])
audit(9,[([i,i+3,i+6],7) for i in (0,1)])
audit(12,[(list(range(i,12,3)),c) for i in range(3) for c in (7,11,13,14)])
