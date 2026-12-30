"""Direct incidence matrices on normalized words, in block and ambient coordinates."""
from itertools import product,combinations
import numpy as np
def points(q,d):
    P=[(0,)*i+(1,)+w[::-1] for i in range(d) for w in product(range(q),repeat=d-i-1)]
    P.sort(key=lambda a:a[::-1])
    return np.array(P,dtype=np.int64)
for q,k,b,target in [(2,6,2,8148),(3,5,2,10116792),(3,6,2,98611596),(3,7,3,4157978913),
                     (5,4,2,338475450),(5,5,2,20251950950),(7,4,2,22150282616),(11,3,1,7711121957)]:
    parts=[list(range(i,min(i+b,k))) for i in range(0,k,b)]
    X=points(q,k)
    W=np.zeros(len(X),dtype=np.int64)
    total=0
    factor=2**len(parts)
    def add(J,L):
        global total
        A=points(q,len(J))
        mult=L*q**(2*b-len(J))
        assert min(mult)>=0
        for h in range(0,len(A),128):
            W[:]+=((X[:,J]@A[h:h+128].T)%q!=0)@mult[h:h+128]
        total+=int(mult.sum())
    def local(P,r):
        return ((P@P.T)%q!=0)@np.array(r,dtype=np.int64)
    for i,J in enumerate(parts):
        P=points(q,len(J))
        add(J,(1<<i)+factor*q*local(P,range(len(P))))
        factor*=q**len(J)
    for J,K in combinations(parts,2):
        P=points(q,len(J+K))
        first=lambda a:next((int(x) for x in a if x),0)
        ratio=lambda x,y:(x*pow(y,-1,q)%q)-1 if x*y else 0
        add(J+K,factor*q*local(P,[ratio(first(a[:len(J)]),first(a[len(J):])) for a in P]))
        factor*=q
    assert total==target and len(set(W))==len(X)==(q**k-1)//(q-1)
    assert min(W)>0 and np.all(W%(q**(2*b-1))==0)
    print(q,k,b,len(W),total)
