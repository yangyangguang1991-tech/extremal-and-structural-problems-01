from math import prod, isqrt, gcd
from functools import lru_cache
@lru_cache(maxsize=100000)
def divisors(n):
    small=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return small+[n//v for v in reversed(small) if v*v<n]
def search(n,C,screen):
    # Detect roots by the signed product equation. A double root is
    # detected by the numerator of the logarithmic derivative.
    D=divisors(C)
    target=(-1)**n*C
    answers=[]
    seen=set()
    def finish(y):
        if y in seen:return
        seen.add(y)
        roots=[0]
        for d in D:
            x=y[0]+d
            if x>sum(y):break
            if x<=y[1]:continue
            v=[x-u for u in y]
            if prod(v)!=target:continue
            roots.append(x)
            if sum(target//t for t in v)==0:
                roots.append(x)
        if len(roots)==n:
            assert all(sum(t**l for t in roots)==sum(t**l for t in y) for l in range(1,n))
            answers.append((tuple(roots),y))
    def walk(y,m,dist):
        j=len(y)
        if j==n:
            if m==1:finish(y)
            return
        # Use simultaneous residual products before generating a new factor.
        lower=y[-1]+2*(screen and j%2==0) if j else 1
        if screen and j>=3:
            b,h=dist
            if j==n-2:
                S,R=divmod(m+b*b-h,b)
                if R:return
                T=S*S-4*m
                if T<0:return
                u=isqrt(T)
                if u*u!=T or (S-u)%2:return
                x=(S-u)//2; z=S-x
                if x<lower or z<x+2*(n%2==1) or (x-b)*(z-b)!=h:return
                finish(y+(x,z))
                return
            if j==n-1:
                if m>=lower and m-b==h:finish(y+(m,))
                return
            for w in divisors(h):
                a=b+w
                if a<lower: continue
                if w**(n-j)>h or a**(n-j)>m:break
                if m%a==0:walk(y+(a,),m//a,(b,h//w))
            return
        if j==n-1:
            if m>=lower:finish(y+(m,))
            return
        for a in divisors(m):
            if a<lower:continue
            if a**(n-j)>m:break
            if screen and j==2:
                for d in D:
                    b=y[0]+d
                    if b>=a:break
                    if b<=y[1]:continue
                    h,r=divmod(C,d*(b-y[1])*(a-b))
                    if not r and (a-b)**(n-3)<=h:walk(y+(a,),m//a,(b,h))
            else:walk(y+(a,),m//a,None)
    walk((),C,None)
    return len(seen),sorted(answers)

for m,count,hits in [(2,754,1),(7,1979,0),(12,2718,0),(14,3364,1)]:
    total,pairs=search(6,7200*m,False)
    assert total==count and len(pairs)==hits
    print(m,total,pairs)
assert [m for m in range(1,15) if m%7 in (0,2,5) and min(m%13,-m%13) in (0,1,2,6)]==[2,7,12,14]
def check(a,b):
    assert all(sum(i**d for i in a)==sum(i**d for i in b) for d in range(1,6))
    return abs(prod(a)-prod(b))
c=check((0,6,8,23,25,31),(1,3,11,20,28,30))
print('gcd',gcd(c,14400))
assert gcd(c,14400)==7200
from itertools import combinations_with_replacement as bags
def unitset(n,p):
    H={s*pow(t,n,p)%p for t in range(1,p) for s in (-1,1)}
    covered=set()
    powers=[[pow(i,j,p) for j in range(1,n)] for i in range(p)]
    # A common translation preserving the difference sets the common sum to zero.
    # This gives a unique last coordinate for n < p.
    signatures={}
    for a in bags(range(p),n-1):
        b=(-sum(a))%p
        if b<a[-1]:continue
        x=a+(b,)
        key=tuple(sum(powers[t][j] for t in x)%p for j in range(1,n-1))
        k=prod(x)%p
        bag=signatures.setdefault(key,[])
        for v in bag:
            assert (v-k)%p
            covered.update((v-k)*s%p for s in H)
        bag.append(k)
        if len(covered)==p-1:break
    return covered
for p in (7,11,13):
    S=unitset(6,p)
    print('sextic',p,sorted(S))
    assert S=={7:{1,6},11:set(range(1,11)),13:{1,2,4,9,11,12}}[p]
primes=[p for p in range(17,1025) if all(p%j for j in range(2,isqrt(p)+1))]
for p in primes:
    H={s*pow(x,6,p)%p for x in range(1,p) for s in (-1,1)}
    missing=set(range(1,p))
    fibers={}
    def mark(d):
        if d%p in missing:missing.difference_update((d*t)%p for t in H)
    if (p-1)%6==0:
        K={pow(i,6,p) for i in range(p)}
        for x in K:
            for y in K:mark(x-y)
            if not missing:break
    for a in range(p):
        if not missing:break
        for b in range(a,p):
            s=(a*a+a*b+b*b)%p
            v=pow(a*b*(a+b),2,p)
            mark(v-fibers.setdefault(s,v))
            if missing:
                u=fibers.setdefault(('other',s),set())
                for w in u:mark(v-w)
                u.add(v)
    if p==37 and missing:
        a=(0,5,12,16,20,21)
        b=(1,1,24,25,29,31)
        assert all((sum(v**j for v in a)-sum(v**j for v in b))%p==0 for j in range(1,6))
        mark(prod(a)-prod(b))
    assert not missing,(p,missing)
print('all units confirmed at',len(primes),'additional primes')