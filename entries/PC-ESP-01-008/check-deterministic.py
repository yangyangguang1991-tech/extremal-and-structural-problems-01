"""Finite checks of the deterministic tests. Python 3.11+ with assertions."""
from itertools import product, combinations
from random import Random
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
rng = Random(520341)

def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n)+1))

def matrix_rank(rows, p):
    a = [list(r) for r in rows]
    if not a:
        return 0
    rank = 0
    for col in range(len(a[0])):
        i = next((j for j in range(rank,len(a)) if a[j][col] % p), None)
        if i is None:
            continue
        a[rank],a[i] = a[i],a[rank]
        inv = pow(a[rank][col],-1,p)
        a[rank] = [(x*inv)%p for x in a[rank]]
        for j in range(rank+1,len(a)):
            c = a[j][col]
            if c:
                a[j] = [(x-c*y)%p for x,y in zip(a[j],a[rank])]
        rank += 1
    return rank

def affine_spaces(p,L,exhaustive):
    # Unique reduced affine bases with zero pivot coordinates for the offset.
    for n in range(L+1):
        pivots = (list(combinations(range(L),n)) if exhaustive else
                  [tuple(sorted(rng.sample(range(L),n))) for _ in range(2)])
        for piv in pivots:
            cells = [(i,j) for i in range(n+1) for j in range(L)
                     if j not in piv and (i==n or j>piv[i])]
            values = (product(range(p),repeat=len(cells)) if exhaustive else
                      [[rng.randrange(p) for _ in cells]])
            for vals in values:
                b = [[int(i<n and piv[i]==j) for j in range(L)] for i in range(n+1)]
                for (i,j),v in zip(cells,vals):
                    b[i][j] = v
                yield b[:-1],b[-1]

def evaluation(p,g,L,all_spaces):
    assert prime(p) and len({pow(g,i,p) for i in range(L+1)})==L+1
    count = tests = exceptional = 0
    for basis,offset in affine_spaces(p,L,all_spaces):
        n = len(basis)
        bad = set()
        for z in range(1,p):
            powers = [[pow(z*pow(g,u,p),j,p) for j in range(1,L+1)] for u in range(L+1)]
            def val(row,y):
                return sum(a*b for a,b in zip(row,y)) % p
            mat = [[val(w,y) for y in basis] for w in powers]
            aug = [r+[(1+val(w,offset))%p] for r,w in zip(mat,powers)]
            if matrix_rank(mat[:n],p)!=n or matrix_rank(aug[:n+1],p)!=n+1:
                bad.add(z)
            for s in range(L+1):
                if z in bad:
                    continue
                m = matrix_rank(mat[:s],p)
                u = matrix_rank(aug[:s],p)
                assert (m,u)==((s,s) if s<=n else (n,n+1))
                if all_spaces:
                    solutions = sum(all((sum(v*x for v,x in zip(c,r[:-1]))+r[-1])%p==0
                                    for r in aug[:s]) for c in product(range(p),repeat=n))
                    assert solutions==(p**(n-s) if s<=n else 0)
                tests += 1
        assert len(bad)<=(2*n+1)*L
        count += 1
        exceptional += len(bad)
    print("Evaluation",p,L,count,tests,exceptional)

def labels():
    # Enumerate all translates in a small prime-field vector space.
    for p,e,Z in [(2,3,4),(3,2,4),(7,1,4)]:
        pts = list(product(range(p),repeat=e))
        zero = (0,)*e
        def val(v):
            return sum(a*p**i for i,a in enumerate(v))
        count = 0
        for v in pts:
            if v==zero:
                continue
            dif = {val(tuple((a+b)%p for a,b in zip(y,v)))-val(y) for y in pts}
            sums = set()
            for j in range(Z):
                step = {(p**j if p<=Z else 1)*x for x in dif}
                sums |= step | {a+b for a in sums for b in step}
                assert 0 not in sums
            count += len(sums)
        print("Small labels",p,e,count)
    # Use integer arithmetic for all distances and floor operations.
    p,Z = 65537,4
    diff = [-7,-1,1,7]
    R = len(diff)
    M = 16*Z**2*R
    assert prime(p) and p>64*Z**2*R
    def ok(a):
        return all(M*min(j*a*v%p,-j*a*v%p)>p*Z for v in diff for j in range(1,Z+1))
    a = next(t for t in range(1,p) if ok(t))
    def c(x):
        return M*((a*x)%p)//p
    total = 0
    for v in diff:
        dif = {c(x+v)-c(x) for x in range(p)}
        sums = {0}
        for j in range(Z):
            sums = {x+y for x in sums for y in dif}
            assert 0 not in sums
        total += len(sums)
    print("Large labels",p,M,a,total)

def prime_test():
    for q,L,d in [(7,2,2),(13,4,3),(17,6,3)]:
        values = [sum(x*q**j for j,x in enumerate(c)) for c in product(range(L+1),repeat=d)]
        assert len(values)==len(set(values))
        m = next(l for l in range(len(values),max(values)+q+30) if prime(l) and l!=q
                 and len({v%l for v in values})==len(values))
        assert all(sum(x*q**j for j,x in enumerate(c))%m
                   for c in product(range(-L,L+1),repeat=d) if any(c))
        print("Polynomial separation",q,L,d,len(values),m)

def slices(p,d,r):
    # Test all matrices. Reconstruct each desired coefficient by actual slice counts.
    k = d+r
    count = target = pairs = 0
    power = {p**i:i for i in range(d)}
    for piv in combinations(range(k),d):
        cells = [(t,h) for t in reversed(range(d)) for h in range(piv[t]+1,k) if h not in piv]
        seen = {key:{} for key in cells}
        for vals in product(range(p),repeat=len(cells)):
            rows = [[int(h==i) for h in range(k)] for i in piv]
            for (t,h),x in zip(cells,vals):
                rows[t][h] = x
            count += 1
            for m,(t,h) in enumerate(cells):
                def testrow(u):
                    return tuple(sum(a*v[j] for v,a in zip(rows,(0,)*t+(1,)+u))%p for j in range(k))
                points = [testrow(a) for a in product(range(p),repeat=d-1-t)]
                terms = [0]*d
                kinds = []
                for mask in range(1<<(h-piv[t]-1)):
                    S = [j for j in range(piv[t]+1,h) if mask & (1<<(j-piv[t]-1))]
                    v = [y[h] for y in points if all(y[j]==0 for j in S)]
                    if not v:
                        kinds.append('E')
                    elif len(set(v))==1:
                        terms[power[len(v)]] += p**mask*v[0]
                        kinds.append('C')
                    else:
                        assert len(set(v))==p
                        kinds.append('U')
                assert 'C' in kinds
                key = (vals[:m],tuple(kinds),tuple(terms))
                if key in seen[t,h]:
                    pairs += 1
                assert seen[t,h].setdefault(key,vals[m])==vals[m]
                target += 1
    print("Coefficient recovery",p,d,r,count,target,pairs)

if __name__=="__main__":
    for L in range(4):
        evaluation(5,2,L,True)
    for L in (6,10,13):
        evaluation(31,3,L,False)
    labels()
    prime_test()
    for case in [(2,3,2),(2,2,3),(3,2,2),(5,2,2)]:
        slices(*case)


def refine_radices():
    # For the digital blocks, compare actual vectors with all short sums of
    # elementary carry vectors. The digit changes are modulo p.
    transitions = 0
    for p,u in [(2,7),(3,4),(5,3),(7,3)]:
        size = p**u
        indices = [x+(p==2 and x>=size//2) for x in range(size)]
        vec = [tuple((x//(p**j))%p for j in range(u)) for x in range(size)]
        one = {tuple(int(i<j) for i in range(u)) for j in range(1,u+1)}
        steps = one | {tuple(-v%p for v in x) for x in one} | {(0,)*u}
        for cap in (1,2,4):
            sums = {(0,)*u}
            for _ in range(cap):
                sums = {tuple((x+y)%p for x,y in zip(a,b)) for a in sums for b in steps}
            assert len(sums) <= (2*u+1)**cap
            for i in range(size):
                for j in range(max(0,i-cap),min(size,i+cap+1)):
                    if abs(indices[i]-indices[j]) <= cap:
                        assert tuple((x-y)%p for x,y in zip(vec[i],vec[j])) in sums
                        transitions += 1
        assert sum(indices)%size==0
    print("Short digital transitions",transitions)

    number = 0
    for p in (5,7,11,17,31,53,101,127,257):
        B = (p-1).bit_length()
        D = []
        factor = 1
        while factor*B*B <= p:
            D.append(B)
            factor *= B
        D.append((p+factor-1)//factor)
        assert D==sorted(D) and B<=D[0]<=D[-1]<=B*B
        end = factor*D[-1]
        assert p<=end and end*B<=p*(B+1)
        def center(a):
            return (a+p//2)%p-p//2
        table, L = [],1
        for v in D:
            row = [(v+2)//2 + (2*(v+1)*center(L*x)+p)//(2*p) for x in range(p)]
            assert sum(row)==p*((v+2)//2)
            assert 0<=min(row)<=max(row)<=v+2
            table.append(row)
            L *= v
        for b in range(p):
            # A new common translation can be used at each position independently.
            delta = [min(abs(row[(x+b)%p]-row[x]) for x in range(p)) for row in table]
            L, value = 1,0
            for j,v in enumerate(D):
                t,u = center(L*b),center(v*L*b)
                assert (v*t-u)%p==0 and (v+1)*abs(t)<(delta[j]+1)*p
                n = (v*t-u)//p
                if j+1<len(D) and delta[j]==delta[j+1]==0:
                    assert n==0
                if delta[j]<=3:
                    assert abs(n)<=4
                L *= v
                value = v*value+n
                number += 1
            assert L*center(b)==p*value+center(L*b)
            if not any(delta):
                assert b==0
    print("Angular transitions",number)

def refine_colors():
    # Large characteristic with one or more ordinary low digits and
    # a rounded high digit. Check all translations in small fields.
    total = 0
    for p,dim,Z,R in [(11,3,2,28),(31,2,3,8),(101,2,4,18),(1031,1,4,4)]:
        cap = 8*Z*Z*R
        P = 1
        while P*p<=cap:
            P *= p
        assert P*p<=p**dim
        T = (cap+P-1)//P
        assert P*T<=2*cap
        # The test set has four elements in the low kernel, with last
        # coordinates +/-1 and +/-2. Remaining differences have nonzero
        # low part. Negation exchanges the two arguments.
        a = next(s for s in range(1,p)
                 if all(T*abs((j*s*b+p//2)%p-p//2)>Z*p
                        for b in (1,2) for j in range(1,Z+1)))
        high = [T*((a*x)%p)//p for x in range(p)]
        for b in (1,2):
            diffs = {high[(x+b)%p]-high[x] for x in range(p)}
            possible = {0}
            for j in range(1,Z+1):
                possible = {v+y for v in possible for y in diffs}
                assert 0 not in possible
                total += 1
        for place in range(dim-1):
            if p**place>=P:
                break
            for a0 in range(1,p):
                # Lower digits of the difference vanish. At this digit the
                # translation can subtract p. Higher terms are multiples of p.
                for j in range(1,Z+1):
                    assert all((j*a0-k*p)%p for k in range(j+1))
                    total += 1
    print("Compressed color checks",total)

if __name__=="__main__":
    refine_radices()
    refine_colors()
