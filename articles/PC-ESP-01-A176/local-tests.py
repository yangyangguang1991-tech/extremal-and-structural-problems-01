"""Exhaust the five-vertex graph states and compare with the cycle orbit."""
from itertools import combinations, permutations
from collections import deque

def need(ok):
    if not ok:raise ArithmeticError("invalid test")
V=range(5)
E=list(combinations(V,2))
def edges(pairs):
    return sum(1<<E.index(tuple(sorted(e))) for e in pairs)
def adjacency(g):
    a=[0]*5
    for k,(i,j) in enumerate(E):
        if g>>k&1:
            a[i]|=1<<j
            a[j]|=1<<i
    return a
def supported(a):
    for x in range(1,32):
        z=0
        for i in V:
            if x>>i&1:z^=a[i]
        yield (x,z)
def cuts(v,S,strong):
    M=[(x,z) for x,z in v if not ((x|z)&~S)]
    forms={(x&b)^(z&a) for (x,z),(a,b) in combinations(M,2)}
    if not strong:return not any(forms)
    return all(any((a&j).bit_count()%2 for a in forms)
               for j in range(1,S) if not j&~S)
def accepts(g):
    v=list(supported(adjacency(g)))
    return (cuts(v,31,True) and all(cuts(v,31^(1<<i),True) for i in V)
            and all(cuts(v,31^(1<<i)^(1<<j),False) for i,j in E))
five={g for g in range(1024) if accepts(g)}
orbit={edges([(p[i],p[(i+1)%5]) for i in V]) for p in permutations(V)}
stack=deque(orbit)
while stack:
    g=stack.popleft()
    for mask in adjacency(g):
        h=g^edges(combinations([i for i in V if mask>>i&1],2))
        if h not in orbit:
            orbit.add(h)
            stack.append(h)
need(five==orbit)
print("Graph masks",1024,"accepted",len(five),"cycle orbit",len(orbit))
# Entries in Z[sqrt(2)] for the unnormalized six-site witness.
from math import comb
w=[(0,-1),(0,0),(0,0),(1,0),(0,0),(0,0),(0,1)]
def entry(k,i,j):
    x=y=0
    for b in range(7-k):
        u,v=w[i+b]
        a,c=w[j+b]
        m=comb(6-k,b)
        x+=m*(u*a+2*v*c)
        y+=m*(u*c+v*a)
    return x,y
need(all(entry(3,i,j)==(3*(i==j),0) for i in range(4) for j in range(4)))
diag=[entry(4,i,i) for i in range(1,4)]
need(diag==[(1,0),(2,0),(1,0)])
print("Four survivors, three central scaled diagonals",*[x for x,y in diag])
