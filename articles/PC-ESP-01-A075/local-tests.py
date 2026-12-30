"""A fixed-frame relaxation tested as a Laurent polynomial over the integers."""
from itertools import combinations
from collections import Counter
V=frozenset(range(8))
def need(x):
    if not x:raise ArithmeticError
def sets(s):
    return [frozenset(map(int,x))for x in s.split()]
rows=[sets(s) for s in ('0123 0124 3567 4567','0135 0246 1237','0145 0236 1247')]
rows.extend([[V-v for v in rows[j]]for j in (1,2)])
rows.extend([sets(s)for s in ('0167 2345','0257 1346','0347 1256')])
A=[frozenset(c)for c in combinations(sorted(V),4)]
P={frozenset([i,j,k,t])for i,j,k,t in combinations(sorted(V),4)if i^j^k^t==0}
T={frozenset({3:4,4:3}.get(i,i)for i in a)for a in P}
B=Counter()
for j,group in enumerate(rows):
    for a in group:B[a]+=1 if j<5 else 2
    for i in V:
        for take in (0,1):
            need(sum((1 if j<5 else 2)for a in group if (i in a)==take)<=2)
need(len(A)==70 and len(P)==14 and sum(B.values())==28)
need(all(B[x]==int(x in P)+int(x in T)for x in A))
for h in map(frozenset,combinations(V,3)):
    need(sum(B[x]for x in A if h<=x)==sum(B[x]for x in A if not h&x)==2)
for h in map(frozenset,combinations(V,6)):
    for i in h:need(sum(B[x]for x in A if i in x and x<=h)==4)
def evalrow(m,groups):
    out=Counter()
    def e(x):
        return sum((4,3,3,2,2,1,1,0)[i]for i in x)-8
    for g in groups:
        for x in g:
            out[2*e(x)]+=6*m[x]
            for y in g:
                out[e(x)+e(y)]+=m[x]*m[y]
    return out
D=evalrow(B,rows)
D.subtract(evalrow({x:2 for x in P},[[x,V-x]for x in P if 0 in x]))
need({k:v for k,v in D.items()if v}=={-2:8,0:-28,2:8})
need(sum(v*2**(k+16)for k,v in D.items())==393216)
print('All 280 scalar and 128 diagonal tests passed')
print('Excess over the reference at two',393216)
