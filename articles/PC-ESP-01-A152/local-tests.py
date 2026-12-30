from math import prod, isqrt, gcd
from functools import lru_cache
@lru_cache(maxsize=12000)
def divisors(n):
    out=[1]; p=2
    while p*p<=n:
        if n%p==0:
            base=out[:]; k=1
            while n%p==0:
                n//=p; k*=p; out.extend([v*k for v in base])
        p+=1
    if n>1:out+= [n*v for v in out]
    return sorted(out)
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
        cap=y[-1] if n%2 else sum(y)
        for d in D:
            x=y[0]+d
            if x>cap:break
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


for n,D,cases in [(4,36,[(1,1,1),(4,1,1),(5,1,1),(6,0,0)]),(5,5040,[(1,2,1),(2,4,1),(5,5,0)]),(7,3326400,[(1,5,0),(1547,326,2)]),(8,302702400,[(2,57,0),(4,76,1)])]:
    for m,count,hits in cases:
        total,pairs=search(n,D*m,True)
        print(n,m,total,len(pairs))
        assert (count is None or total==count) and len(pairs)==hits
a=(19,67,273,385,702,814,1020,1068)
b=(0,130,184,474,613,903,957,1087)
assert all(sum(x**j for x in a)==sum(x**j for x in b) for j in range(1,8))
assert abs(prod(a)-prod(b))==83288438828277883200
print('gcd',gcd(prod(a)-prod(b),1210809600))

total=0
for m in range(1,1548):
    number,hits=search(7,3326400*m,True)
    total+=number
    if hits:print(m,hits)
    assert len(hits)==(2 if m==1547 else 0)
assert total==74169
print('all multipliers in size seven',total)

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

# The extra pairs are data from the article's local-73c.cjs.
extra=[[4,17,[[[1,1,1,6],[0,8,9,9],6]],"all"],[5,31,[[[5,3,23,21,23],[7,7,9,25,27],3],[[2,23,27,0,6],[1,12,24,26,26],8]],"all"],[5,41,[[[6,31,3,38,38],[5,9,9,23,29],7]],"all"],[5,61,[[[31,20,46,30,16],[1,12,22,53,55],4]],"all"],[7,29,[[[14,25,13,9,28,18,27],[2,3,5,12,16,17,21],3],[[20,6,11,6,4,8,28],[3,5,17,18,21,24,24],4],[[19,10,4,16,10,15,21],[8,11,12,12,14,14,24],6],[[16,4,23,18,7,5,4],[0,11,11,12,24,24,24],8]],"all"],[7,43,[[[28,0,39,23,41,1,39],[17,18,18,18,30,30,40],3],[[12,12,7,32,2,35,37],[1,21,21,26,31,39,41],4],[[15,35,30,40,30,39,23],[4,5,10,11,11,20,22],9],[[8,8,16,3,35,1,13],[22,24,30,31,32,32,42],10]],"all"],[7,71,[[[3,17,40,32,58,33,45],[6,22,27,60,60,60,64],7]],"all"],[7,113,[[[27,40,29,2,43,82,61],[3,45,48,53,58,87,103],10]],"all"],[7,127,[[[13,101,48,99,78,69,28],[0,22,42,59,86,109,118],10]],"all"],[8,29,[[[10,27,7,18,18,14,2,22],[0,1,6,9,11,17,17,28],1],[[25,17,8,9,17,8,24,13],[4,7,10,10,20,21,21,28],2]],"all"],[7,13,[[[1,1,2,2,4,4,9],[0,0,5,10,10,12,12],9]],"all"],[7,17,[[[1,1,1,2,9,10,13],[0,3,4,11,12,12,12],6]],"all"]]
for n in [4,5,7,8]:
    cutoff=4096 if n==8 else (n*(n-1)+1)**2
    count=0
    for p in range(n+1,cutoff+1):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        count+=1
        if p<=17:
            S=unitset(n,p)
            if len(S)!=p-1:print('restricted',n,p,sorted(S))
            continue
        # Representatives for the missing nonzero unit cosets.
        H={s*pow(x,n,p)%p for x in range(1,p) for s in (-1,1)}
        if len(H)==p-1:
            assert {4:36,5:5040,7:5145940800,8:1210809600}[n]%p
            continue
        missing=set(range(1,p))
        def add(t):
            z=t%p
            if z in missing:missing.difference_update((w*z)%p for w in H)
        if (p-1)%n==0:
            # Scaling a nonzero nth-power level to one suffices.
            for t in {pow(x,n,p) for x in range(p)}:add(1-t)
        if n==8 and missing:
            assert (p-1)%4==0
            vals=sorted({pow(x,4,p)for x in range(p)})
            pp={}
            for u in vals:
                if not missing:break
                for v in vals:
                    if v>u:break
                    products=pp.setdefault((u+v)%p,[])
                    for w in products:add(u*v-w)
                    products.append((u*v)%p)
        for e,q,pairs,tag in extra:
            if (e,q)==(n,p):
                for x,y,d in pairs:
                    assert all((prod(t-a for a in x)-prod(t-b for b in y))%p==d for t in range(n))
                    add(d)
        assert not missing,(n,p,len(missing))
    print('checked primes',n,count)
