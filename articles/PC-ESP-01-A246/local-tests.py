"""Exact row rank and an exhaustive Fourier test on forced binary slopes."""
from fractions import Fraction
from itertools import product
def rank(a):
    piv={}
    for r in a:
        row=list(map(Fraction,r))
        for j in sorted(piv):
            if row[j]:row=[x-row[j]*y for x,y in zip(row,piv[j])]
        for j,v in enumerate(row):
            if v:
                piv[j]=[x/v for x in row]
                break
    return len(piv)
def masks(n):
    last=1<<(n-1)
    for j in range(n):yield last,(1<<n)-(1<<j),-1j
    yield 1,1,-1j
    yield last+1,2*last-2,-1j
    for i in range(1,n-1):
        b=1<<(i-1)
        yield b*3,b*3,-1
        yield b*3+last,b+2*last-4*b,-1
    yield last//2,last+last//2,-1j
    yield last+last//2,last//2,1j
def bit(z):
    return z.bit_count()%2
def rank_check(n):
    rs=[]
    for m,h,k in masks(n):
        rs.append([(-1)**bit(j&h)+int(j==m) if bit(h&m) else -int(j==m) for j in range(1,2**n)])
    return rank(rs),rank([[x-y for x,y in zip(r,rs[0])]for r in rs[1:]])
def fits(n,d):
    for m,h,k in masks(n):
        freq=[0,0,0]
        for j in range(2**n):
            r=j^m
            z=1j if j==0 else -1j if r==0 else 1
            freq[d[j]-d[r]+1]+=k*(-1)**bit(j&h)*z
        target=-1 if k==1j else 1
        if freq!=[target,0,target]:return False
    return True
def count(n):
    d=[None]*(1<<n)
    d[0]=0
    for m,h,k in masks(n):
        v=bit(h&m)
        if d[m] not in (None,v):return 0
        d[m]=v
    holes=[j for j,x in enumerate(d)if x is None]
    total=0
    for flags in product((0,1),repeat=len(holes)):
        for j,x in zip(holes,flags):d[j]=x
        total+=fits(n,d)
    return total
for n in range(2,15):
    if n==3:continue
    even=sum(1<<j for j in range(1,n-2,2))
    d=[int(j>0 and bit(j&((even<<1) if n%2 and j&(1<<(n-2)) else even))==0) for j in range(1<<n)]
    assert fits(n,d),n
r=[rank_check(n)for n in range(2,7)]
print('Exact ranks',r)
s=[count(n) for n in range(2,6)]
print('Numbers of paths',s)
assert s==[1,0,3,54]
assert r==[(2,2),(7,7),(12,11),(15,14),(18,17)]
