from math import prod
from itertools import product
from collections import Counter
from fractions import Fraction as F
a=[1-F(k,6*(k+5)) for k in range(8)]
assert a[7]**4<a[1]**2*prod(a[3:7])
assert F(327578,100000)**18<12**9*prod(a)**2<F(327579,100000)**18
for m in (3,4,5,6,7,8,10,12,20,40,100):
    w=[1]
    for j in range(1,m-1):w.append(-w[-1]-(w[-5] if j>=5 else 0))
    w.append(-sum(w))
    pivots={}
    ways=[]
    count=total=0
    for c in range(3):
        root=[m-1]*m
        for i in range(1,m-1):
            if i%3==c:
                for d in (0,1,5):
                    if i>=d:
                        assert root[i-d]==m-1
                        root[i-d]=i
        leaves=[j for j,r in enumerate(root) if r!=j]
        def divergence(L):
            v=[0]*m
            for j,l in zip(leaves,L):
                v[j]+=l
                v[root[j]]-=l
            return tuple(v)
        assert divergence([w[j] for j in leaves])==tuple(w)
        for j in leaves:
            count+=1
            total+=abs(w[j])
            q=(1<<j)^(1<<root[j])
            t=(q<<(m*c))^(q<<(m*((c+1)%3)))
            while t and t.bit_length() in pivots:t^=pivots[t.bit_length()]
            if t:pivots[t.bit_length()]=t
        if m<=8:
            ways.append(Counter(map(divergence,product(*(range(0,x+(1 if x>0 else -1),1 if x>0 else -1) for x in (w[j] for j in leaves))))))
    assert len(pivots)==2*m-2==count-1 and total==3+2*sum(map(abs,w[1:-1]))
    stat="-"
    if ways:
        v=sum(prod(t[i] for t in ways) for i in ways[0])
        assert v==2
        stat=f"{v}/{prod(sum(t.values()) for t in ways)}"
    print(m,count,len(pivots),total,2*total,stat)
