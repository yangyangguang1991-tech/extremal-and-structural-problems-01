"""Independent set-cover search with Python integer domains indexed by edges."""
from itertools import combinations,product,permutations
from collections import Counter
def bits(v):
    while v:
        t=v&-v
        yield t.bit_length()-1
        v^=t
def solve(q):
    n=q*3
    pairs=list(combinations(range(n),2))
    def partitions(S):
        if not S:
            yield ()
            return
        u=min(S)
        for a,b in combinations(sorted(S-{u}),2):
            t={u,a,b}
            for tail in partitions(S-t):yield (t,)+tail
    P=list(partitions(set(range(n))))
    assert len(P)=={3:280,4:15400}[q]
    E=[sum(1<<j for j,(a,b) in enumerate(pairs) if any(a in T and b in T for T in p)) for p in P]
    F=E[0]
    def key(j):
        return min(sorted(tuple(len(x&y) for x in order) for y in P[j]) for order in permutations(P[0]))
    reps={}
    for i,G in enumerate(E):
        if (G&F).bit_count() in (2,3):reps.setdefault(str(key(i)),G)
    assert len(reps)==2*q-4
    for G in reps.values():
        w=(F&G).bit_count()
        A=[e for e in E if not e&F&G and 1<=(e&F).bit_count()<=4-w and 1<=(e&G).bit_count()<=4-w and (e&F).bit_count()+(e&G).bit_count()<=4]
        # At a state S, only edges of multiplicity one can be completed.
        # Precompute all pairwise intersections by parallel bit operations.
        mask=[sum(1<<j for j,e in enumerate(A) if e>>k&1) for k in range(len(pairs))]
        def masks(e):
            u=v=z=t=0
            for h in bits(e):
                b=mask[h]
                t|=z&b
                z|=v&b
                v|=u&b
                u|=b
            return u,v,z,t
        tab=list(map(masks,A))
        ALL=(1<<len(A))-1
        calls=0
        def search(l,once,allowed,one,two,used):
            nonlocal calls
            calls+=1
            assert l<n-1
            if allowed.bit_count()<n-1-l:return
            pivot=ALL
            size=len(A)+1
            for h in bits(once):
                T=allowed&mask[h]
                cnt=T.bit_count()
                if not cnt:return
                if cnt<size:pivot,size=T,cnt
            assert once
            for j in bits(pivot):
                e=A[j]
                D=tab[j]
                rem=allowed&D[0]&~D[w]
                # A repeated edge cannot lie in a third chosen partition.
                for h in bits(e&once):rem&=~mask[h]
                new=[]
                deg=0
                for a,u,f in used:
                    gap=(a&e).bit_count()-1
                    deg+=gap
                    if u+gap>2:break
                    rem&=~f[3-u-gap]
                    new.append((a,u+gap,f))
                else:
                    if deg>2:continue
                    rem&=~D[3-deg]
                    rem&=~(two&D[1]|one&D[2])
                    nxttwo=two|D[2]|(one&D[1])
                    search(l+1,once^e,rem,one|D[1],nxttwo,new+[(e,deg,D)])
        f,g=masks(F),masks(G)
        search(2,F^G,ALL,f[1]|g[1],f[2]|g[2]|(f[1]&g[1]),[(F,w-1,f),(G,w-1,g)])
        print(n,len(P),w,len(A),calls,"no completion")
for q in (3,4):solve(q)
def check(rows,limit,columns):
    hits=Counter()
    for r,s in combinations(rows,2):
        M=tuple(i for i,(a,b) in enumerate(zip(r,s)) if a==b)
        assert len(M)<=limit
        if len(M)==limit:hits[M]+=1
    assert len(hits)==len(list(combinations(range(columns),limit)))
    return Counter(hits.values())
for n,part in [[10,[[0,1,3,5],[2,9],[4,8],[6,7]]],[17,[[-1,0,1],[2,12,16],[3,5,11],[4,7,15],[6,13,8],[9,10,14]]],[41,[[0,2,-1],[3,4,5],[12,25,22],[29,16,19],[36,40,10],[32,28,17],[37,23,18],[35,8,13],[15,39,33],[7,24,30],[31,38,6],[27,20,11],[1,9,21],[34,26,14]]],[47,[[36,31,15],[4,9,25],[17,32,39],[2,34,27],[37,28,24],[3,12,16],[8,45,26],[13,23,42],[6,33,41],[10,30,22],[14,11,0],[40,43,7],[35,5,29],[38,21,44],[-1,1,46],[18,19,20]]]]:
    labels={x:i for i,b in enumerate(part) for x in b}
    assert sorted(labels)==list(range(n-len(labels),n))
    rows=[[labels[(x-j)%n if x!=-1 else -1] for j in range(n)] for x in labels]
    assert all(sum(a==b for a,b in zip(u,v))==2 for u,v in combinations(rows,2))
    hist=check(rows,2,n)
    assert hist==({1:45} if n==10 else {1:n*(n-3)//2,2:n})
    print(n,hist)
    if n in [41,47]:
        gaps=[]
        for j in [-1]+list(range(1,n//2+1)):
            U=[i for i in range(n) if labels[i]==labels[(i+j)%n if j!=-1 else -1]]
            assert len(U)==2
            gaps.append(min((U[0]-U[1])%n,(U[1]-U[0])%n))
        assert set(gaps)==set(range(1,n//2+1))
        print(gaps)
print(check([x for x in product(range(2),repeat=4) if not sum(x)%2],2,4))
print(check([[pow(x-t,3,7) for t in range(7)] for x in range(7)],2,7))
