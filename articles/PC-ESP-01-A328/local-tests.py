"""Small checks of marked cycles and doubling orbits. Python 3.10 or later."""
from itertools import combinations, permutations
from math import prod, isqrt
primes=[p for p in range(3,9001,2) if all(p % d for d in range(3,isqrt(p)+1,2))]
for bound in (31,1000,5000,9000):
    q=[p for p in primes if p<=bound]
    print('Prime count, ordinary columns, augmented columns, last square',
          len(q),sum((p-1)//2 for p in q),sum((p+1)//2 for p in q),q[-1]**2)
total=short=fold=good=all_good=checks=0
for p in primes:
    if p>41:break
    h=(p-1)//2
    labels=range(1,h+1)
    r={(a,b):min(a*pow(b,-1,p)%p,-a*pow(b,-1,p)%p) for a in labels for b in labels}
    def ratios(c):
        return [r[c[i-1],c[i%len(c)]] for i in range(1,len(c)+1)]
    def sorted_cycle(u):
        return [u[0]]+sorted(u[1:],key=lambda a:r[u[0],a])
    gt=set()
    for d in range(2,min(h,6 if p<=19 else 4)+1):
        for u in combinations(labels,d):
            exists=False
            for rest in permutations(u[1:]):
                c=(u[0],)+rest
                rr=ratios(c)
                P=prod(rr)
                assert P%p in (1,p-1)
                total+=1
                if P in (p-1,p+1) and d>=3:
                    assert list(c)==sorted_cycle(u)
                    exists=True
                    if d==3:
                        good+=1
                        gt.add(u)
                        fold+=int(2*rr[0]*rr[1]==p+1)
                for R in (3,4,5):
                    if 2*R>=p:continue
                    # B=p/(2R). Compute its bin index with integer powers.
                    j=1
                    while p**(j+1)<=P*(2*R)**(j+1): j+=1
                    assert p**j<=P*(2*R)**j
                    marks=[0]
                    acc=1
                    for i,x in enumerate(rr,1):
                        acc*=x
                        if i<d and acc>=R:
                            marks.append(i)
                            acc=1
                    flag=acc<R
                    short+=int(flag)
                    bounds=marks+[d]
                    segs=[(i,t) for i,t in zip(marks,bounds[1:])]
                    for z in labels:
                        if z in [c[i] for i in marks]:continue
                        pos=[]
                        for i,t in segs:
                            rz=r[c[i],z]
                            if rz>=R or (t==d and flag and rz>=r[c[i],c[0]]):continue
                            assert rz<prod(rr[i:t])
                            pos.append(i)
                        assert len(pos)<=j
                        if z in c:assert any(i in pos and i<c.index(z)<t for i,t in segs)
                        if len(pos)>=2:
                            for i,t in zip(pos,pos[1:]+[pos[0]+d]):
                                assert prod((rr+rr)[i:t])*2*R>p
                        checks+=1
                    for i,t in segs:
                        assert list(c[i+1:t])==sorted(c[i+1:t],key=lambda z:r[c[i],z])
            if d>=4:
                gt_all=all(v in gt for v in combinations(u,3))
                for a in u:
                    if all(v in gt for v in combinations(u,3) if a in v):
                        assert exists
                assert exists==gt_all
                all_good+=int(gt_all)
                if gt_all:
                    assert prod(ratios(sorted_cycle(u))) in (p-1,p+1)
print('Cycles, short return flags, eligible-set checks',total,short,checks)
print('Good triples, folds, larger good sets',good,fold,all_good)
assert short*fold*all_good>0
for p in primes:
    if p<7 or p&(p+1):continue
    k=(p+1).bit_length()-1
    seen=set()
    for c in range(1,p):
        if c in seen:continue
        A=sorted({c*pow(2,j,p)%p for j in range(k)})
        seen.update(A)
        assert len(A)==k and sum(A)%p==0 and (2*(sum(A)//p)-k)%p
        assert sum(pow(a,p,p*p) for a in A)%(p*p)==0
        Q={a:(pow(a,p-1,p*p)-1)//p for a in A}
        # Two distinct sums already refute the constant-polynomial condition.
        t0=sum(a*Q[a]%p for a in A)
        assert any(sum(a*(Q[a]-t)%p for a in A)!=t0 for t in range(1,p))
    print('Doubling prime, orbit length, signed cosets',p,k,len(seen)//k)

# Every labelled graph on at most six vertices. The largest independent
# set is the complement of a minimum cover.
from fractions import Fraction
cases=[0]*4
for n in range(1,7):
    edges=[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
    for mask in range(1<<len(edges)):
        ee=[e for i,e in enumerate(edges) if mask>>i&1]
        independent=[s for s in range(1<<n) if all((s&e)!=e for e in ee)]
        t=min(3,n-max(s.bit_count() for s in independent))
        cases[t]+=1
        assert 1-Fraction(len(independent),1<<n)>=(0,Fraction(1,4),Fraction(7,16),Fraction(1,2))[t]
print('Graphs by cover number 0, 1, 2, at least 3',*cases)
