from itertools import combinations_with_replacement as lists,permutations
from collections import Counter,defaultdict
from math import prod
def states(p):
    E={1,p-1}
    U=set(range(1,p))
    def part(a):
        return min(a,p-a)
    def refl(x):
        return tuple(sorted(-v%p for v in x))
    for n in range(1,p):
        groups=defaultdict(list)
        for a in lists(range(p),n):
            # A polynomial of degree at most n-1 is constant iff its
            # values at n distinct arguments are equal.
            lev=[prod(i-x for x in a)%p for i in range(n)]
            groups[tuple((y-lev[0])%p for y in lev[1:])].append((a,lev[0]))
        O=Counter()
        S=Counter()
        for block in groups.values():
            for (a,z),(b,w) in permutations(block,2):
                u=(z-w)%p
                assert u
                O[u]+=1
                if (refl(a)==b if n%2 else refl(a)==a and refl(b)==b):
                    S[u]+=1
        def summary(c):
            assert all(c[v]==c[p-v] for v in U)
            return [c[v] for v in range(1,(p+1)//2)]
        print('terminal',p,n,summary(O),summary(S))
        if n==p-1: assert set(O)==set(S)==E
    for d in range(p):
        O=set(); S=set(); cases={}
        for bag in lists(range(p),d):
            full=set(range(p))-set(bag)
            vals={part(prod(i-v for v in bag)%p) for i in full}
            cand={u for u in U if all(u*x%p in E for x in vals)}
            O.update(cand)
            if refl(bag)==bag:
                S.update(cand)
                if p==7 and d==6:
                    key=(bag.count(0),tuple(sorted([bag.count(i) for i in (1,2,3)],reverse=True)))
                    assert cases.setdefault(key,sorted(vals))==sorted(vals)
        print('deficit',p,d,sorted(O),sorted(S))
        if cases:
            for key in sorted(cases):print(key,cases[key])
            assert O==U and S=={1,2,5,6}
            assert {part(prod(i-v for v in (2,4,5,6,6,6))%7) for i in (0,1,3)}=={2}
for p in (5,7):
    states(p)
for p,a in [(5,1),(7,2)]:
    empty=a
    B=1
    for j in range(1,80):
        assert empty==a*p**(j-1)+a*(p**(j-1)-2**(j-1))//(p-2)
        empty,B=p*empty+a*B,2*B
print('counts through length 79')