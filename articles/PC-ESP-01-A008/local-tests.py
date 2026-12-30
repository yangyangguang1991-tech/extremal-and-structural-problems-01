"""Test the second construction over F4 and a split rational prime."""
from itertools import product
from math import isqrt
from functools import lru_cache
if not __debug__:raise RuntimeError("Enable assertions")

def mul(x,y):
    if not x or not y:return 0
    return 1+(x+y-2)%3
def dot(a,b):
    s=0
    for i,j in zip(a,b):s^=mul(i,j)
    return s
@lru_cache(None)
def pp(d):
    return [(0,)*j+(1,)+u for j in range(d)for u in product(range(4),repeat=d-j-1)]
def example(k):
    limit=4*(2**k-1)**2
    p=7
    while p<=limit or any(p%m==0 for m in range(2,isqrt(p)+1)):p+=6
    z=next(j for j in range(2,p) if (j*j+j+1)%p==0)
    lift=[0,1,z,z*z%p]
    assert all(lift[mul(u,v)]==lift[u]*lift[v]%p for u,v in product(range(4),repeat=2))
    def encode(x):
        return sum(lift[t]*2**j for j,t in enumerate(x))%p
    assert len({encode(x) for x in product(range(4),repeat=k)})==4**k
    columns={}
    for idx in product(range(k),repeat=3):
        cols=tuple(sorted(set(idx)))
        d=len(cols)
        pts=pp(d)
        labels=[]
        for x in pts:
            val=1
            for j in idx:val*=lift[x[cols.index(j)]]*2**j
            labels.append(val%p)
        for c in pts:
            m=sum((4*int(dot(c,y)!=0)-3)*f for y,f in zip(pts,labels))
            m=m*pow(4**(d-1),-1,p)%p
            col=tuple(c[cols.index(j)]if j in cols else 0 for j in range(k))
            columns[col]=columns.get(col,0)+m
    seen=set()
    for x in pp(k):
        w=sum(m for y,m in columns.items()if dot(x,y))
        assert w>0 and w%p==pow(encode(x),3,p) and w not in seen
        seen.add(w)
    assert len(seen)==(4**k-1)//3
    assert sum(columns.values())<=21*k**3*(p-1)
    print('Dimension',k,'prime',p,'root',z,'weights',len(seen),'length',sum(columns.values()))

if __name__=='__main__':
    for k in range(1,6):example(k)
