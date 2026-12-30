"""Direct enumeration on prime fields. Use python -B point-slices.py."""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions.")
def allspaces(p,k,d):
    for piv in combinations(range(k),d):
        free=[(t,h) for t,i in enumerate(piv) for h in range(i+1,k) if h not in piv]
        for data in product(range(p),repeat=len(free)):
            a=[[int(j==i) for j in range(k)] for i in piv]
            for (t,h),v in zip(free,data):
                a[t][h]=v
            yield piv,a

def examine(p,k,d):
    total=Counter()
    r=k-d
    for piv,a in allspaces(p,k,d):
        allv=[tuple(sum(x*y for x,y in zip(coeff,col))%p for col in zip(*a))
              for coeff in product(range(p),repeat=d)]
        projective=[x for x in allv if next((v for v in x if v),0)==1]
        assert len(projective)==(p**d-1)//(p-1)
        total["spaces"]+=1
        total["points with multiplicity"]+=len(projective)
        u=piv[-1]+1-d
        blank=d*u-1 if piv[0]==0 else d*(u-1)+1
        prefixes=[h for h in range(piv[-1]) if h not in piv]
        def rank(subset):
            n=len({tuple(v[j] for j in subset) for v in allv})
            return next(t for t in range(d+1) if p**t==n)
        for j in range(2,r+1):
            domain=tuple(range(d+j-1))
            for T in combinations(domain,d-1):
                b=rank(T)
                for i in T:
                    pts=[v for v in allv if v[i]==1 and all(v[t]==0 for t in T if t!=i)]
                    if not pts:continue
                    assert len(pts)==p**(d-b)
                    for h in domain:
                        if h in T:continue
                        c=Counter(v[h] for v in pts)
                        if len(c)>1:
                            assert len(c)==p and len(set(c.values()))==1
                            continue
                        if j<=u:
                            # Find an actual full-rank auxiliary slice giving this value.
                            ok=False
                            for U in combinations([v for v in range(d+u-1) if v!=h],d-1):
                                if i not in U or rank(U)!=d-1:continue
                                subset=[v for v in allv if v[i]==1 and all(v[t]==0 for t in U if t!=i)]
                                if all(v in pts for v in subset) and len(subset)==p:
                                    assert all(v[h] in c for v in subset)
                                    ok=True
                                    break
                            assert ok
                            total["embedded constant tests"]+=1
                            total["dependent embeddings"]+=int(b<d-1)
                        else:
                            assert d*(j-1)+d-b>d*u
        for t,i in enumerate(piv):
            lead=[v for v in projective if v[i]==1 and not any(v[:i])]
            assert len(lead)==p**(d-t-1)
            for h in range(i+1,k):
                for s in range(min(d,h-i)):
                    for S in combinations(range(i+1,h),s):
                        g=max(h+1-d,h-i-s)
                        if g>r:continue
                        fibers={}
                        for v in lead:fibers.setdefault(tuple(v[j] for j in S),[]).append(v)
                        rho=next(t0 for t0 in range(d) if p**t0==len(fibers))
                        assert rho<=s
                        shift=(d-1)*int(i==0 and g>=2 and s<d-1)
                        power=s+d*(g-1)-shift
                        assert power>=0
                        hits=0
                        for tau in range(p):
                            rhs=tuple(pow(tau,n+1,p) for n in range(s))
                            pts=fibers.get(rhs,[])
                            if not pts:
                                assert rho<s
                                continue
                            hits+=1
                            assert len(pts)==p**(d-t-1-rho)
                            counts=Counter(v[h] for v in pts)
                            if len(counts)>1:
                                assert len(counts)==p and len(set(counts.values()))==1
                                total["uniform slices"]+=1
                                continue
                            assert h not in piv
                            total["constant slices"]+=1
                            deg=power+next(m for m in range(d+1) if p**m==len(pts))
                            if rho==s and u>=2:assert deg!=blank
                            if h>piv[-1]:
                                j=h+1-d
                                assert deg>=d*j-t-1
                                if deg==d*j-t-1:assert g==j and rho==s and shift==0
                                total["terminal excesses"]+=int(rho<s)
                            elif u==1:
                                assert h in prefixes and rho==s
                            if set(S)=={v for v in piv if i<v<h}:
                                assert rho==s
                                val=(a[t][h]+sum(rhs[n]*a[piv.index(v)][h] for n,v in enumerate(S)))%p
                                assert counts[val]==len(pts)
                                total["pivot translations"]+=1
                        if rho<s:assert hits<=s
                        else:assert hits==p
        if u>=2:
            assert blank-d*u in (-1,1-d)
            assert min(d*(u-1),d*u-2)+1<=blank
    print(p,k,d,dict(sorted(total.items())))
    return total
if __name__=="__main__":
    allcounts=Counter()
    for args in [(2,5,2),(3,5,2),(2,6,3),(3,5,3),(2,6,4)]:
        allcounts.update(examine(*args))
    assert allcounts["dependent embeddings"]>0 and allcounts["terminal excesses"]>0
    print("All direct slice checks passed.")
