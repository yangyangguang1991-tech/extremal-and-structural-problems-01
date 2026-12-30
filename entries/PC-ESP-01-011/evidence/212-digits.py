"""Independent cube summation via binary digits, with small direct checks.
The input is a truncated progression, optionally with two exceptional labels.
Python 3.10+; standard library only. No Walsh transform or external input.
"""
from functools import lru_cache
from fractions import Fraction
from itertools import product
from math import prod
import json
cube=range(8)
planes=[tuple((h&x).bit_count()%2 ^ b for x in cube) for h in cube for b in (0,1)]
perms=[]
for a,b,c in product(range(1,8),repeat=3):
    image=(0,a,b,a^b,c,c^a,c^b,c^a^b)
    if len(set(image))<8:continue
    for u in cube:perms.append(tuple(x^u for x in image))
assert len(perms)==1344
classes={}
def orbit(key):
    if key not in classes:
        for p in perms:classes[tuple(key[i] for i in p)]=key
    return classes[key]
def combine(n,M,terms):
    # Distribute the product of eight linear combinations of basis functions.
    counts={}
    for table in terms:
        if not all(table):continue
        for choices in product(*table):
            ids=tuple(i for i,c in choices)
            k=orbit(ids)
            counts[k]=counts.get(k,0)+prod(c for i,c in choices)
    return sum(v*state(n,M,k) for k,v in counts.items() if v)
@lru_cache(None)
def state(n,M,k):
    # Basis g=(1_{x<M}, x 1_{x<M}, 1_{x=M}, 1_{x=0}).
    if n==0:
        assert M==0
        return int(all(i in (2,3) for i in k))
    trans=[]
    for b in (0,1):
        # Evaluate each g_i at 2*x+b in terms of g_j at x.
        basis=(((0,1),(2,int(b<M%2))),
               ((0,b),(1,2),(2,(M-1)*int(b<M%2))),
               ((2,int(b==M%2)),),((3,int(b==0)),))
        trans.append([tuple((i,x) for i,x in row if x) for row in basis])
    return combine(n-1,M//2,([trans[b][i] for b,i in zip(bits,k)] for bits in planes))
def evaluate(n,M,A,B,h0,h1):
    assert 2<=M<2**n
    # f(0)=h0, f(1)=h1, f(i)=A+B*i for 2<=i<M, f(i)=0 otherwise.
    rows=[]
    for b,h in enumerate((h0,h1)):
        row=((0,A+B*b),(1,2*B),(2,(A+B*(M-1))*int(b<M%2)),(3,h-A-B*b))
        rows.append(tuple((i,x) for i,x in row if x))
    return combine(n-1,M//2,([rows[b] for b in bits] for bits in planes))
def direct(n,M,A,B,h0,h1):
    f=[h0,h1]+[(A+B*i if i<M else 0) for i in range(2,2**n)]
    return sum(f[x]*f[x^i]*f[x^j]*f[x^k]*f[x^i^j]*f[x^i^k]*f[x^j^k]*f[x^i^j^k]
               for x,i,j,k in product(range(2**n),repeat=4))
if __name__=='__main__':
    tests=0
    for n in (2,3,4):
        for M in range(2,2**n):
            args=(n,M,40,-2,50,44)
            assert evaluate(*args)==direct(*args)
            tests+=1
    for n,M in ((4,8),(4,15),(3,2)):
        args=(n,M,12,0,12,12)
        assert evaluate(*args)==direct(*args)
        tests+=1
    state.cache_clear()
    m=3674011
    S=sum(i*i for i in range(100001,101406))
    H=S+m*m
    R=S-m*m
    A=2*m*101407
    B=-2*m
    assert 5*H>R>A+B*2>A+B*1406>0
    rem=[R]+[A+B*i for i in range(2,1407)]
    assert sum(i*i for i in rem)==H*H
    assert 2*sum(rem)<75*H
    num=evaluate(11,1407,A,B,5*H,R)
    r=Fraction(num,(26*H**2)**4)
    print(json.dumps(dict(method='binary affine recursion',checks=tests,group=len(perms),
          cacheStates=state.cache_info().currsize,rank=1407,purity=str(r)),indent=2))
