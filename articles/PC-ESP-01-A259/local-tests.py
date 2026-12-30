"""Integer rate checks and independent cyclic gap tests."""
from itertools import combinations
def L(b,m):
    return (2**b-m)*2**m+m*2**(m-1)
assert L(4,4)==224
for b,m in ((3,1),(5,11),(6,32)):
    assert L(b,m)**8>224**(b+m)
for d in range(24,2049):
    q,u=divmod(d,8)
    old=224**q*2**u-(4*q+u)
    b,m=(0,0) if u<4 else ((3,1) if u<7 else (4,3))
    step=q+int(m>0)
    r=d-4*q-m
    seen=set()
    for i in range(step):
        S={i+k*step for k in range(4 if i<q else b)}
        assert max(S)<r and seen.isdisjoint(S)
        assert all(min((x-y)%r,(y-x)%r)>=3 for x,y in combinations(S,2))
        seen.update(S)
    val=224**q*2**(r-len(seen))*(L(b,m) if m else 1)-r
    assert val<old if m else val==old
    if d in (24,28,2048):print('dimension',d,'ring',r,'vertices' if d<100 else 'digits',val if d<100 else len(str(val)))
assert 2**3*L(3,1)**2-9==1791
