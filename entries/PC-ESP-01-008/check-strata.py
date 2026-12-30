"""Finite checks for combined auxiliary labels. Python 3.12, standard library only."""
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions.")

def spaces(p,d,r):
    k=d+r
    for piv in combinations(range(k),d):
        free=[(t,h) for t,i in enumerate(piv) for h in range(i+1,k) if h not in piv]
        for data in product(range(p),repeat=len(free)):
            rows=[[int(i==j) for j in range(k)] for i in piv]
            for (t,h),x in zip(free,data):
                rows[t][h]=x
            yield piv,rows

def flags(p,d,r):
    k=d+r
    seen=set()
    count=empty=uniform=constant=late=0
    for piv,rows in spaces(p,d,r):
        count+=1
        cells={}
        for t,i in enumerate(piv):
            points=[tuple((rows[t][j]+sum(a*b[j] for a,b in zip(v,rows[t+1:])))%p for j in range(k))
                    for v in product(range(p),repeat=d-1-t)]
            for h in range(i+1,k):
                L=h-i-1
                for s in range(min(d-1,L)+1):
                    g=h-i-s
                    if g>r:
                        continue
                    for S in combinations(range(i+1,h),s):
                        values=[v[h] for v in points if all(v[j]==0 for j in S)]
                        if not values:
                            empty+=1
                            continue
                        n=next(n for n in range(d) if p**n==len(values))
                        if len(set(values))>1:
                            uniform+=1
                            assert all(values.count(a)*p==len(values) for a in range(p))
                            continue
                        constant+=1
                        assert h not in piv
                        z=s+n
                        rho=d-1-t-n
                        assert 0<=rho<=s and d-1-t<=z<d+min(d-1,r-1)
                        assert 1<=g<=r
                        j0=sum(j not in piv for j in range(i+1,h+1))
                        if z==d-1-t:
                            assert g>=j0
                        if z>=d:
                            late+=1
                        bitset=sum(1<<j for j in S)
                        cells[z,g]=cells.get((z,g),0)+p**bitset*values[0]
        key=piv,tuple(sorted((slot,v) for slot,v in cells.items() if v))
        assert key not in seen
        seen.add(key)
    gaussian=prod(p**(k-i)-1 for i in range(d))//prod(p**(d-i)-1 for i in range(d))
    assert len(seen)==count==gaussian
    print("q d r, spaces, empty, uniform, constant, high",p,d,r,count,empty,uniform,constant,late)

def interval_checks():
    n=0
    for d,r in ((2,3),(3,2),(5,6),(6,5),(7,7),(7,8),(8,7)):
        for piv in combinations(range(d+r),d):
            for t,i in enumerate(piv):
                for h in range(i+1,d+r):
                    if h in piv:
                        continue
                    between=h-i-1
                    m=sum(i<a<h for a in piv)
                    j0=h-i-m
                    for s in range(min(d-1,between)+1):
                        g=h-i-s
                        if g>r:
                            continue
                        for rho in range(max(0,s-(between-m)),min(m,s)+1):
                            z=d-1-t+s-rho
                            assert z>=d-1-t and z<=d-1+min(d-1,r-1)
                            assert 1<=g<=r
                            assert z!=d-1-t or g>=j0
                            n+=1
    print("Pivot, target, size and feasible rank combinations",n)

def prime_check():
    q=101
    widths=(2,2,2)
    codes=[sum(a*q**j for j,a in enumerate(row)) for row in product(*(range(2**w) for w in widths))]
    assert len(set(codes))==64
    for ell in range(64,4000):
        if ell==q or any(ell%i==0 for i in range(2,ell)):
            continue
        if len({n%ell for n in codes})==len(codes):
            print("Finite polynomial example, codes and separating prime",len(codes),ell)
            return
    raise ArithmeticError("No prime in the test range")

def rounding():
    def rnd(a,b):
        return (1 if a>=0 else -1)*((2*abs(a)+b)//(2*b))
    n=0
    for L in (3,4,9):
        for m in range(2,76):
            vals=[rnd(2*j+1-m,2*L) for j in range(m)]
            assert sum(vals)==0
            for i,a in enumerate(vals):
                for j,b in enumerate(vals):
                    assert a!=b or abs(i-j)<=L
                    n+=1
    print("Ordered index pairs including rounding ties",n)

for test in ((2,2,3),(2,3,3),(2,4,2),(3,2,2),(3,3,2),(5,2,2)):
    flags(*test)
interval_checks()
prime_check()
rounding()
for d,r in ((7,7),(7,8),(8,7),(10,10)):
    T=r*(d+min(d,r)-1)
    A=6*d*r*T+2
    assert T==sum(r for z in range(d+min(d,r)-1))
    assert A<(d+r)*(d+r-1)//2*(d*(6*d*r+3)+2)
    print("d r, places, exponent",d,r,T,A)
