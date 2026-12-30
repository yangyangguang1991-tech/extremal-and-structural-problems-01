"""Cofactor and alternating-form checks for the three graph states in A184."""
from itertools import combinations
from collections import Counter
if not __debug__: raise RuntimeError("Keep assertions enabled")
from functools import lru_cache

one="001202100 000001212 100122210 201002211 002002201 212220122 122221021 011102200 020112100"
two="030220213 300210001 000133311 221010013 213102322 003020023 203030021 101122200 311323100"
row="00012222100"
three=" ".join(row[-i:]+row[:-i]if i else row for i in range(11))

def run(q,text):
    g=[tuple(map(int,u))for u in text.split()]
    n=len(g);s=n//2
    assert all(g[i][j]==g[j][i] and (i!=j or not g[i][j]) for i in range(n)for j in range(n))
    add=[[(x+y)%3 if q==3 else x^y for x in range(q)]for y in range(q)]
    mul=[[i*j%3 for i in range(3)]for j in range(3)]if q==3 else [[0]*4,[0,1,2,3],[0,2,3,1],[0,3,1,2]]
    neg=[0,2,1]if q==3 else list(range(4))
    def tot(xs):
        r=0
        for x in xs:r=add[r][x]
        return r
    def dot(v,w):return tot(mul[a][b]for a,b in zip(v,w))
    def basis(S):
        C=[r for r in range(n) if r not in S]
        @lru_cache(None)
        def minor(cols):
            if not cols:return 1
            rr=C[len(cols)-1]
            return tot(mul[g[rr][a]][(neg if (len(cols)-1-i)%2 else range(q))[minor(cols[:i]+cols[i+1:])]]for i,a in enumerate(cols))
        I=next(t for t in combinations(S,len(C))if minor(t))
        vs=[]
        for j in S:
            if j in I:continue
            c=I+(j,)
            v=[0]*n
            for i,a in enumerate(c):
                t=minor(c[:i]+c[i+1:])
                v[a]=neg[t] if i%2 else t
            assert v[j]!=0
            gv=list(map(lambda r:dot(r,v),g))
            assert not any(gv[h] for h in C)
            vs.append((v,gv))
        return vs
    for size in [s+1,s+2]:
        hist=Counter()
        for S in combinations(range(n),size):
            vecs=basis(S)
            forms=[[add[mul[u[i]][w[i]]][neg[mul[v[i]][z[i]]]]for i in S]for (u,z),(v,w) in combinations(vecs,2)]
            if size==s+1:
                assert len(vecs)==1
                hist[0]+=1
                continue
            assert len(vecs)==3
            assert all(tot(f)==0 for f in forms)
            assert all(any(f[j]for f in forms) for j in range(size))
            # Use each nonempty side excluding the first site.
            cuts=[D for t in range(1,size) for D in combinations(range(1,size),t) if not any(tot(f[i]for i in D) for f in forms)]
            if q==3 and S==(1,2,3,4,5,6):assert [tuple(S[b] for b in d)for d in cuts]==[(2,3,6)]
            hist[len(cuts)]+=1
        print(n,q,size,sorted(hist.items()))
    # A full rank s by s+1 matrix for every selection above transposes to
    # an injective matrix for each complementary s-set.
    return dict(hist)
assert run(3,one)=={0:72,1:12}
assert run(4,two)=={0:84}
assert run(4,three)=={0:154,1:143,3:33}
