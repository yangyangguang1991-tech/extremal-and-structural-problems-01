"""Enumerate class partitions and possible aggregate counts using convex relaxation."""
from itertools import combinations_with_replacement as choices
from math import comb

def check(t):
    if not t:raise ArithmeticError("count failed")

def pairs(v):return sum(comb(x,2) for x in v)
def cap(x):return min(comb(x,2),11*(x//2)//2,5*x//2)
def types(n):
    return [v[::-1] for v in choices(range(9),4) if sum(v)==n]
print("Capacities",list(map(cap,range(9))))
for n in (22,23):
    possible=[v for v in types(n) if sum(map(cap,v))>=55]
    print(n,possible)
    check(set(possible)==({(8,8,6,0)} if n==22 else {(8,8,7,0),(8,8,6,1),(6,6,6,5)}))
# Check singleton patterns with the odd class first in both directions.
single=[e for e in choices(range(16),3) if len(set(e))==3 and
        all(sum(x//4==i for x in e)%2==(i==0) and sum(x%4==i for x in e)%2==(i==0)
            for i in range(4))]
check(len(single)==9 and all(sum(x//4==0 for x in e)==sum(x%4==0 for x in e)==1 for e in single))
print("Singleton patterns",len(single))
for n in range(27,33):
    groups={}
    for v in types(n):
        groups.setdefault(sum(x%2 for x in v),[]).append((pairs(v),v))
    minima={i:min(r)[0] for i,r in groups.items()}
    print(n,"class minima",sorted(minima.items()))
    if n==27:
        check(minima=={1:79,3:78})
        check(sorted(groups[1])[0]==(79,(8,7,6,6)) and sorted(groups[1])[1][0]>=81)
    # Minimize E1 and maximize E2 jointly for each sorted parity list.
    survivors=[]
    for L in choices(sorted(groups),12):
        e1=sum(minima[t] for t in L)
        ceiling=sum(i*((n-t)//2) for i,t in enumerate(L))
        slack=ceiling-2*e1+3*comb(n,2)
        if slack>=0:survivors.append((L.count(3),slack))
    if n>27:check(not survivors)
    else:
        check(sorted(survivors)==[(0,15),(1,6)])
        for k,s in survivors:
            check(12-k-s//4>=9 and 4*comb(9,2)+s < n*comb(4,2))
        print("Remaining parity patterns (number with three odd cells, slack)",survivors)
print("Necessary interval",24,26)
