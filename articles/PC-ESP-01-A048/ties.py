"""Classify the exchange graphs from all tie patterns by enumerating sign functions."""
from collections import Counter
from itertools import combinations
from functools import lru_cache
if not __debug__: raise RuntimeError('Enable assertions.')

@lru_cache(None)
def classes(E):
    # E lies in a four-dimensional quotient with labels below 16.
    planes=[(1<<a)|(1<<b)|(1<<c)|(1<<d) for a,b,c,d in combinations(range(len(E)),4)
            if E[a]^E[b]^E[c]^E[d]==0]
    def mask(u,v):
        return sum((((u&x).bit_count()^v)&1)<<k for k,x in enumerate(E))
    affine={mask(i,j) for i in range(16) for j in range(2)}
    signs={s for s in range(1<<len(E)) if all((s&p).bit_count()%2==0 for p in planes)}
    assert affine<=signs
    if affine==signs: return 1
    shift=1<<(len(E)-1)
    assert signs==affine|{s^shift for s in affine}
    return 2

def project(x,h):
    k=h.bit_length()-1
    if x>>k&1:x^=h
    return ((x>>(k+1))<<k)|(x&((1<<k)-1))

pairs={h:[(x,x^h,project(x,h)) for x in range(16) if x<x^h] for h in range(1,16)}
@lru_cache(None)
def outgoing(h,E0):
    out=[]
    for v in range(1,16):
        if h==v:continue
        d=project(v,h)
        if classes(E0+(8,8+d))==2:out.append(v)
    return tuple(out)

def graph(c):
    adj=[set() for j in range(16)]
    for h,row in pairs.items():
        E0=tuple(p for x,y,p in row if c[x]!=c[y])
        for v in outgoing(h,E0):adj[v].add(v^h)
    assert all(v in adj[w] for v in range(1,16) for w in adj[v])
    reach={1}
    while True:
        prev=set(reach)
        for x in prev:reach.update(adj[x])
        if reach==prev:return tuple(sorted(reach))

def exceptional(c):
    last=0
    for i in range(0,16,4):
        a,b,d,e=c[i:i+4]
        if a>b==d==e:continue
        if a==b==d>e:last+=1
        else:return False
    return last%2==1

hist=Counter()
for mask in range(1<<15):
    c=[18]
    for i in range(15):c.append(c[-1]-((mask>>i)&1))
    got=graph(c)
    hist[got]+=1
    assert got==((1,2,3) if exceptional(c) else (1,))
    if got!=(1,):
        # Swap low bits, retaining every interior weight.
        assert all(c[x]==c[(x&12)|((x&1)<<1)|((x&2)>>1)] for x in range(16))
        invariant=0
        for i in range(0,16,4):
            end=i+(1 if c[i]>c[i+1] else 3)
            assert c[end-1]>c[end]
            for j in range(end):invariant^=j
        assert invariant==3
print('Interior tie patterns:',sum(hist.values()))
print('Displacements reaching only 1:',hist[1,])
print('Displacements reaching 1, 2 and 3:',hist[1,2,3])
print('Different quotient sets tested:',classes.cache_info().currsize)
assert hist==Counter({(1,):32704,(1,2,3):64})