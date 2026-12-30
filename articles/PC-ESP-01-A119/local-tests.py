"""Enumerate rooted zero-angle neighborhoods before choosing the positive subgraph."""
from itertools import combinations_with_replacement,combinations,permutations,product
def classify(n,k):
    s=n-k
    if s<3:return set()
    found=set()
    for excess in combinations_with_replacement(range(n),8-n):
        deg=[3+excess.count(v) for v in range(n)]
        if deg[1:s]!=sorted(deg[1:s],reverse=True) or deg[s:]!=sorted(deg[s:],reverse=True):continue
        for first in combinations_with_replacement(range(1,s),deg[0]):
            if len(set(first))<2:continue
            fixed={i for i in first if deg[i]==3}
            if any(first.count(i)>1 for i in fixed):continue
            color=[(-deg[i],-first.count(i)) for i in range(n)]
            if color[1:s]!=sorted(color[1:s]):continue
            # Relabel only among identical classes of degree, sign and root incidence.
            perms=[(0,)+p+q for p in permutations(range(1,s)) for q in permutations(range(s,n)) if all(color[i]==color[j] for i,j in enumerate(p+q,1))]
            edges=[(0,i) for i in first]
            left=[0]+[deg[j]-first.count(j) for j in range(1,n)]
            def visit(v):
                if v==n:
                    seen={0}
                    while True:
                        more=seen|{i for i,j in edges if j in seen}|{j for i,j in edges if i in seen}
                        if seen==more:break
                        seen=more
                    if len(seen)==n:
                        key=min(tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in edges)) for p in perms)
                        found.add(key)
                    return
                targets=[u for u in range(v+1,n) if left[u] and not(v in fixed and u>=s)]
                for end in combinations_with_replacement(targets,left[v]):
                    if any(end.count(u)>left[u] or ((v in fixed or u in fixed) and end.count(u)>1) for u in set(end)):continue
                    for u in end:
                        left[u]-=1
                        edges.append((v,u))
                    visit(v+1)
                    for u in end:
                        edges.pop()
                        left[u]+=1
            visit(1)
    return found
triples=set()
for n in range(6,9):
    for k in range(3,n-2):
        cases=classify(n,k)
        print('Vertices, positive sites, marked bases',n,k,len(cases))
        assert len(cases)==({6:10,7:5,8:1}[n] if k==3 else 0)
        if n==6:
            for edges in cases:
                a,b=sorted([1,2],key=lambda j:-edges.count((0,j)))
                def mult(i,j):return edges.count(tuple(sorted((i,j))))
                keys=sorted([(mult(a,i),mult(b,i),i) for i in [3,4,5]],reverse=True)
                w=[z[2] for z in keys]
                triples.add((mult(a,b),tuple(z[0] for z in keys),tuple(z[1] for z in keys),tuple(mult(i,j) for i,j in combinations(w,2))))
def digits(v):return ''.join(map(str,v))
rows={str(c)+digits(a)+digits(b)+digits(d) for c,a,b,d in triples}
assert rows==set('0110003200 0110102101 0110111011 0110201002 0200021011 0200111002 1100011111 1100020021 1100110012 2000100112'.split()),rows
print('Six-site rows',sorted(rows))
