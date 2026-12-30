"""Additional exact checks. Run this file inside its article code directory."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter, deque
from pathlib import Path
import json,re
here=Path(__file__).resolve().parent
if not __debug__:raise ValueError('Enable assertions')

def schur(cert):
    def at(x,k):
        return sum(t*k**j for j,t in enumerate(reversed(x)))
    V=[v for v in product([0,1],*([range(-3,4)]*3))
       if all(1<=at(v,k)<=k*(k+1)*(k+2)-2 for k in range(3,8))]
    V.sort(key=lambda x:at(x,7))
    assert len(set(at(v,7) for v in V))==len(V)==cert['vertices']==463
    index={x:i for i,x in enumerate(V)}
    E=set()
    for i,P in enumerate(V):
        a,b,c,d=P
        if a:continue
        for j,Q in enumerate(V):
            e,f,g,h=Q
            R=(b+e,c-b+f,d-c+g,h-d)
            if R in index and all(at(P,k)!=at(Q,k) for k in range(3,7)):
                E.add(tuple(sorted((i,j,index[R]))))
    assert len(E)==cert['edges']==6837
    adj=[[] for v in V]
    for e in E:
        for x in e:adj[x].append(tuple(i for i in e if i!=x))
    words=iter(cert['proof'])
    counts=Counter()
    def visit(allowed,used,queue):
        pivot=next(words)
        counts['nodes']+=1
        while queue:
            u=queue.popleft()
            c=allowed[u]
            assert c in (1,2,4)
            for a,b in adj[u]:
                if allowed[a]==c:v=b
                elif allowed[b]==c:v=a
                else:continue
                if not (allowed[v]&c):continue
                allowed[v]^=c
                if allowed[v]==0:
                    assert pivot==-1
                    counts['leaves']+=1
                    return
                if allowed[v] in (1,2,4):queue.append(v)
        assert isinstance(pivot,int) and 0<=pivot<len(V) and allowed[pivot].bit_count()>=2
        choices=[i for i in range(3) if allowed[pivot]&(1<<i)]
        # Previously unused colors are equivalent until the second is chosen.
        if len(used)<2:
            unused=set(range(3))-used
            assert all(not (m&sum(1<<i for i in unused)) or
                       all(m&(1<<i) for i in unused) for m in allowed)
            choices=[i for i in choices if i in used or i==min(unused)]
        assert choices
        for c in choices:
            row=allowed.copy()
            row[pivot]=1<<c
            visit(row,used|{c},deque([pivot]))
    visit([7]*len(V),set(),deque())
    assert next(words,'end')=='end'
    assert counts['nodes']==cert['nodes']==24972 and counts['leaves']==12508
    print('Vertices',len(V),'edges',len(E),'records',counts['nodes'],'leaves',counts['leaves'])


schur(json.loads((here/'schur-tree.json').read_bytes()))
