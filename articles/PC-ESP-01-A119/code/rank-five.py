"""Enumerate possible minimum rooted inversions of cycle rank five.

The labels are the root, the other zero-angle sites, then the positive sites.
Edges may repeat. No test evaluates an Ising partition function.
"""
from collections import Counter
from itertools import permutations, product

def allocations(caps, total):
    if not caps:
        if total == 0:
            yield ()
        return
    for step in range(min(total, caps[0]) + 1):
        for more in allocations(caps[1:], total-step):
            yield (step,) + more

def graphs(caps, i=0, E=()):
    n = len(caps)
    if i >= n-1:
        if not any(caps):
            yield E
        return
    for row in allocations(caps[i+1:], caps[i]):
        new = caps[:i]+(0,)+tuple(c-x for c,x in zip(caps[i+1:],row))
        if 2*max(new) > sum(new):
            continue
        yield from graphs(new, i+1, E+tuple((i,j) for j,c in enumerate(row,i+1) for _ in range(c)))

def canonical(E,n,z):
    W = Counter(E)
    N = [set() for _ in range(n)]
    for i,j in E:
        N[i].add(j)
        N[j].add(i)
    R = {0}
    for _ in range(n):
        R |= set().union(*(N[j] for j in R))
    if len(R)<n:
        return None
    return min(tuple(W[tuple(sorted((p[i],p[j])))] for i in range(n) for j in range(i+1,n))
               for a,b in product(permutations(range(1,z)),permutations(range(z,n)))
               for p in [(0,)+a+b])

def screen(n,z):
    found=set()
    for extras in allocations((8-n,)*n,8-n):
        d=tuple(3+c for c in extras)
        for row in allocations(d[1:z],d[0]):
            root={j for j,c in enumerate(row,1) if c}
            if len(root)<2 or (n==6 and any(d[j]==3 for j in root)):
                continue
            if any(d[j]==3 and (row[j-1]>1 or z<4) for j in root):
                continue
            rem=(0,)+tuple(d[j]-row[j-1] for j in range(1,z))+d[z:]
            links=tuple((0,j) for j,c in enumerate(row,1) for _ in range(c))
            for E in graphs(rem,1,links):
                for j in root:
                    if d[j]==3:
                        neighbors={a+b-j for a,b in E if j in (a,b)}
                        if len(neighbors)<3 or max(neighbors)>=z:
                            break
                else:
                    key=canonical(E,n,z)
                    if key is not None:
                        found.add(key)
    return found

def main():
    rows=['0110003200','0110102101','0110111011','0110201002',
          '0200021011','0200111002','1100011111','1100020021',
          '1100110012','2000100112']
    # Each row has one multiplicity and three lists of length three.
    def graph(spec):
        return tuple((a,b) for a,b,c in spec for _ in range(c))
    def tail(a,p):
        return graph([(a,p,1),(p,p+1,1),(p,p+2,1),(p+1,p+2,2)])
    expected={6:[],7:[],8:[]}
    for code in rows:
        assert len(code)==10
        c,*u=map(int,code)
        def attach(i,j,p):
            return graph([(i,p+k,u[k]) for k in range(3)]+
                         [(j,p+k,u[3+k]) for k in range(3)]+
                         [(p,p+1,u[6]),(p,p+2,u[7]),(p+1,p+2,u[8])])
        expected[6].append(graph([(0,1,2),(0,2,1),(1,2,c)])+attach(1,2,3))
        if c==1:
            base=graph([(0,1,2),(0,2,1),(1,2,1),(2,3,1)])
            expected[7].append(base+attach(1,3,4))
    expected[7].append(base+((1,3),)+tail(3,4))
    expected[7].append(tuple((i,j) for i in range(4) for j in range(i+1,4))+tail(1,4))
    expected[8].append(((0,1),(0,2),(0,3),(1,2),(2,3),(1,4),(3,4))+tail(4,5))
    for n in (6,7,8):
        for z in range(3,n-2):
            observed=screen(n,z)
            needed=expected[n] if n-z==3 else []
            want={canonical(E,n,z) for E in needed}
            assert None not in want and len(want)==len(needed)
            assert observed==want,(n,z,len(observed),len(want-observed))
            print('vertices',n,'positive',n-z,'classes',len(want))

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    main()
