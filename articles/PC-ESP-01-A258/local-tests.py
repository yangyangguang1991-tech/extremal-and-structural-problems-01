"""Check every colex prefix at small lengths by union of neighbor sets."""
from math import comb
for n in range(7,17):
    allowed={m for m in range(1<<n) if m.bit_count()>=6}
    even=sorted([a for a in allowed if not a.bit_count()%2],key=lambda a:(-a.bit_count(),a))
    odd=allowed-set(even)
    hit=set()
    largest=0
    for j,x in enumerate(even,1):
        t=x.bit_count()
        if j==1 or t!=last:
            shadow=set()
            count=0
        last=t
        count+=1
        shadow.update(x^(1<<k) for k in range(n) if x>>k&1)
        hit.update(y for k in range(n) if (y:=x^(1<<k)) in odd)
        assert len(hit)-j<=comb(n-1,t)+len(shadow)-count
        largest=max(largest,len(hit)-j)
    assert hit==odd
    print(n,len(even),len(odd),largest)
