"""A separate check using perfect matchings, affine permutations, and free vertices."""
from fractions import Fraction
from functools import lru_cache, reduce
from itertools import product
from operator import xor
from collections import Counter
if not __debug__:
    raise RuntimeError("Run without optimization.")
V=range(16)
pairs={v:[(x,x^v) for x in V if x<x^v] for v in range(1,16)}
def score(w,v):
    return sum(w[x]*w[y] for x,y in pairs[v])
def kind(w):
    t=[]
    for j in range(0,16,4):
        a,b,c,d=w[j:j+4]
        if a>b==c==d:t.append(0)
        elif a==b==c>d:t.append(1)
        else:return False
    return sum(t)%2==1
def eval_affine(images,x):
    return images[0]^reduce(xor,(a for j,a in enumerate(images[1:]) if x&(1<<j)),0)
def map_test(f):
    data=(f[0],)+tuple(f[1<<j]^f[0] for j in range(4))
    assert set(f)==set(V) and all(eval_affine(data,x)==f[x] for x in V)
def diff(v):
    return v.bit_length()
@lru_cache(None)
def endmap(size,v):
    # Send the two independent vectors (all ones, v) to (all ones, 1).
    def extend(a):
        bs=[0]
        for x in (size-1,a,1,2,4,8):
            if x<size and x not in bs:bs.extend([x^y for y in bs])
        return bs
    z=extend(v)
    u=extend(1)
    f=[u[z.index(i%size)]+size*(i//size) for i in V]
    map_test(f)
    assert f[v]^f[0]==1 and all(f[j]==j for j in V if j%size in (0,size-1))
    return f
@lru_cache(None)
def translate_map(size,pattern):
    # v is the all-ones vector. The low linear part sends it to one.
    v=size-1
    for a,b,c in product(range(2),repeat=3):
        def mv(x):
            j=x//size
            return x^((v^1) if ((x&1)^a^((j&1)*b)^((j>>1)*c)) else 0)
        f=[mv(i) for i in V]
        if all(p<0 or f[j*size+p*v]==j*size+p*v for j,p in enumerate(pattern)):
            map_test(f)
            assert f[v]^f[0]==1
            return f
    return None

def matchable(w,v):
    if v==1:return True
    size=1<<diff(v)
    pattern=[]
    for j in range(0,16,size):
        b=w[j:j+size]
        if b[1]!=b[-2]:return False
        if v==size-1 and b[0]>b[1] and b[-2]>b[-1]:return False
        pattern.append(0 if b[0]>b[1] else 1 if b[-2]>b[-1] else -1)
    phi=(endmap(size,v) if v!=size-1 else translate_map(size,tuple(pattern)))
    if phi is None:
        assert v==3 and kind(w)
        cuts=[j+1 if w[j]>w[j+1] else j+3 for j in range(0,16,4)]
        assert all(w[k-1]>w[k] for k in cuts)
        assert reduce(xor,(x for k in cuts for x in range(k)))==v
    else:
        assert all(w[phi[x]]==w[x] for x in V)
        assert phi[0]^phi[v]==1
    return True
hist=Counter()
for m in range(1<<15):
    w=tuple((19-(m&((1<<j)-1)).bit_count())**2 for j in V)
    top=score(w,1)
    for v in range(1,16):
        score_v=score(w,v)
        assert score_v<=top and (score_v==top)==matchable(w,v)
        if score_v==top: hist[v]+=1
    if kind(w):hist['exceptional']+=1
assert hist['exceptional']==64
print("All 491520 weight-pattern and displacement combinations checked.")
print("Maximizing displacement frequencies:", [hist[v] for v in range(1,16)])
print("Patterns distinguished by the intrinsic sum:",hist['exceptional'])

# Count affine maps by specifying the images of a free affine basis.
def direct(a):
    ans=0
    for i,j,k,l in product(a,repeat=4):
        t=i^j^k^l
        if i^t not in a or j^t not in a or k^t not in a or l^t not in a:continue
        ans+=a[i]*a[j]*a[k]*a[l]*a[i^t]*a[j^t]*a[k^t]*a[l^t]
    return ans
for w in ((200,10,10,10,9,8,8,8,7,6,6,6,5,5,5,4,3,2),
          tuple(range(18,0,-1)),(10,9,9,9,9,9,9,8,8,8,8,7,7,7,7,6,6,6),
          (15,)*18):
    interior=dict(enumerate(w[:16]))
    first=direct(interior|{16:w[16],17:w[17]})
    x=tuple(y*y for y in w[:16])
    for v in range(1,16):
        value=direct(interior|{16:w[16],16^v:w[17]})
        assert first-value==168*w[16]**2*w[17]**2*(score(x,1)-score(x,v))
    if w[0]==200:
        ans=Fraction(first,sum(t*t for t in w)**4)
        assert ans==Fraction(320166152309275163,347534329548848642)
        print("Exact purity:",ans)
print("Affine-basis enumerations of 60 weighted arrangements agree.")
