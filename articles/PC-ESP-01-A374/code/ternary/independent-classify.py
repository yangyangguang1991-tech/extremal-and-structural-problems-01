"""Independent full circuit grouping and contact-annihilator verification in a second gauge."""
from independent_fan import *
from functools import lru_cache
from collections import Counter
# Independent raw source list came from tree interpolation and fraction-free Gaussian kernel.
def treeset(E,dim=9):
    z=(0,)*dim;h=[tuple(int(i==j)for j in range(dim))for i in range(9)]
    s=[None]*3;t=[None]*3;s[2]=z # different vertex potential convention
    for _ in range(6):
        for e in reversed(E):
            i,j=divmod(e,3)
            if s[i]is not None:t[j]=tuple(x-y for x,y in zip(h[e],s[i]))
            elif t[j]is not None:s[i]=tuple(x-y for x,y in zip(h[e],t[j]))
    if None in s or None in t:return None
    U=[tuple(x+y for x,y in zip(s[i],t[j]))for i in range(3)for j in range(3)]
    assert all(U[x]==h[x]for x in E)
    return [tuple(x-y for x,y in zip(h[i],U[i]))for i in range(9)]
@lru_cache(None)
def get_mask(mask):
    X=[i for i in range(9)if mask>>i&1]
    for E in it.combinations(reversed(X),5): # choose different gauge/basis convention
        u=treeset(E)
        if u is not None:
            free=tuple(i for i in X if i not in E);return free,tuple(u[i]for i in free)
    return None
def nullbasis(A,k):
    piv=echelon(A,k);out=[]
    for f in range(k):
        if f in piv:continue
        v=[Q(0)]*k;v[f]=Q(1)
        for i in sorted(piv,reverse=True):
            a=piv[i];v[i]=-sum((a[j]*v[j] for j in range(i+1,k)), Q(0))/a[i]
        out.append(primitive(v))
    return out
def isfacet(C):
    T=511
    for s in C:
        if len(s)<2:return False
        u=0
        for v in s:u|=v
        T&=u
    Tdata=get_mask(T)
    if Tdata is None:return False
    free,_=Tdata;k=len(free)
    if not k:return False
    spaces=[]
    for s in C:
        eq=[]
        for mask in s:
            g=get_mask(mask&T)
            if g is None:return False
            _,E=g;eq.extend(tuple(r[i]for i in free)for r in E)
        spaces.extend(nullbasis(eq,k))
    return len(spaces)-len(echelon(spaces,k))==1
@lru_cache(None)
def local(r):
    z=lower(r);return tuple(z),tuple(sum(1<<i for i in c)for c in z.values())
def partitions(items):
    if not items:
        yield()
        return
    x,*tail=items
    for p in partitions(tail):
        yield ((x,),)+p
        for j,b in enumerate(p):
            yield p[:j]+((x,)+b,)+p[j+1:]
perms=[tuple(3*a[j]+b[i]if t else 3*a[i]+b[j]for i in range(3)for j in range(3)) for a,b in it.product(it.permutations(range(3)),repeat=2)for t in [0,1]]
def canonical(P):
    h=[[max(a[i]for a in f)for i in range(9)]for f in P]
    z=[-sum(t[i]for t in h)for i in range(9)]
    r=[[[h[j][i]-a[i]for i in range(9)]for a in f]for j,f in enumerate(P)]
    g=math.gcd(*z,*[x for f in r for a in f for x in a]);assert g>0
    best=None
    for p in perms:
        a=[z[i]//g for i in p]+[len(r)]
        blocks=sorted(tuple([len(f)]+[v for row in sorted(tuple(x[i]//g for i in p)for x in f)for v in row])for f in r)
        a+=list(it.chain.from_iterable(blocks));a=tuple(a)
        if best is None or a<best:best=a
    return best
seen=set();complete={};grouped=0;complete_count=0
for A,w in sorted(found):
    for part in partitions(list(range(len(A)))):
        if len(part)<2:continue
        H=[tuple(sum(w[i]*rr[A[i]][j]for i in b)for j in range(4))for b in part]
        if any(not any(x)for x in H):continue
        grouped+=1;d=math.gcd(*it.chain.from_iterable(H));H=tuple(sorted(tuple(x//d for x in a)for a in H))
        if H in seen:continue
        seen.add(H);B=[local(r)for r in H];C=[c for p,c in B]
        if not isfacet(C):continue
        complete_count+=1;P=[p for p,c in B];K=canonical(P);complete.setdefault(K,B)
assert (grouped,len(seen),complete_count,len(complete))==(54907,10219,2533,72)
print('PASS independent grouping complete',grouped,len(seen),complete_count,len(complete),flush=True)
out=set();tried=passed=0
for B in complete.values():
    opts=[tuple(s for n in range(2,len(p)+1)for s in it.combinations(range(len(p)),n))for p,c in B]
    for S in it.product(*opts):
        tried+=1;C=[tuple(c[i]for i in s)for (p,c),s in zip(B,S)]
        if not isfacet(C):continue
        passed+=1;P=[tuple(p[i]for i in s)for (p,c),s in zip(B,S)];out.add(canonical(P))
assert (tried,passed,len(out))==(7258,136,114)
record=json.load(open('facets.json'))
expected=set()
for x in record:
    a=tuple(x['z'])+(len(x['r']),)+tuple(v for f in x['r']for v in ([len(f)]+[v for row in f for v in row]))
    expected.add(a)
assert out==expected
open('independent-keys.txt','w').write('\n'.join(' '.join(map(str,a))for a in sorted(out))+'\n')
print('PASS independent full grouping and all deletion tests',tried,passed,len(out),flush=True)
