"""Search norm levels, then independently check product valuations."""
from math import isqrt,prod,gcd
from itertools import combinations_with_replacement as pairs,groupby
from collections import Counter
def val(a):
    assert a
    return (a&-a).bit_length()-1
def points(M):
    for v in range(2,isqrt(M)+1,4):
        for u in range(1,isqrt(M-v*v)+1,2):
            yield u*u+v*v,u*v//2,u,v
def realize(P,h):
    return sorted((h+e*(u+t*v))//2 for m,a,u,v in P
                  for e in [-1,1] for t in [-1,1])
def test(A,B):
    assert len(A)==len(B)==8 and len(set(A+B))==16
    assert all(sum(x**j for x in A)==sum(y**j for y in B) for j in range(1,8))
    c=prod(A)-prod(B)
    e=val(c)
    assert sum(A)%8==sum(B)%8==4
    for X,Y in [(A,B),(B,A)]:
        assert all(sum(val(x-y) for y in Y)==e for x in X)
        g=2**(e-4)
        assert Counter(x%g for x in X)==Counter({k:8//g for k in range(g)})
        assert not set(x%(2*g) for x in X)&set(y%(2*g) for y in Y)
    return c,e

def run():
    found=[]
    for M,G in groupby(sorted(points(600445)),lambda z:z[0]):
        K=sorted((x[1]**2+y[1]**2,(x,y)) for x,y in pairs(G,2))
        for key,L in groupby(K,lambda r:r[0]):
            for (_,P),(_,Q) in pairs(L,2):
                a,b,c,d=[z[1]**2 for z in P+Q]
                if a*b==c*d:continue
                h=max(u+v for m,t,u,v in P+Q)
                X,Y=sorted([realize(P,h),realize(Q,h)])
                if gcd(*X,*Y)>1:continue
                z,e=test(X,Y)
                assert abs(z)==abs((a-c)*(a-d))
                found.append((M,h,key,abs(z),e))
                print(X,Y,z)
    print(found)
    assert found==[(67405,367,440724762,3665689134307200,7),
                   (600445,1087,21542167602,83288438828277883200,6)]
    u,v=[prod(x*x for x in w) for w in [(5,14,23,24),(2,16,21,25)]]
    assert val(u-v)==8 and gcd(u-v,found[-1][3])==(u-v)//4==302702400
run()
