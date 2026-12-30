"""Exact bipartite matching from complementary forbidden balls."""
from collections import deque
from itertools import combinations

def cut(r):
    bad=set()
    bits=[1<<j for j in range(r)]
    for i in range(r):
        b=bits[(i-1)%r]+bits[(i+1)%r]
        for central in (0,bits[i]):
            for flip in (0,*bits):
                bad.add(b^central^flip)
    return set(range(1<<r))-bad

def saturate(r,A):
    left=sorted((u for u in A if u and u.bit_count()%2==0),reverse=True)
    right={u for u in A if u.bit_count()%2}
    assert len(left)+1==len(right)==(1<<(r-1))-r*(r-2)
    masks=[1<<i for i in range(r-1,-1,-1)]
    match={}
    for u in left:
        fifo=deque([u])
        prev={u:None}
        t=None
        while fifo and t is None:
            v=fifo.popleft()
            for h in masks:
                y=v^h
                if y not in right:continue
                if y not in match:
                    t=y
                    break
                w=match[y]
                if w not in prev:
                    prev[w]=(v,y)
                    fifo.append(w)
        assert t is not None
        while True:
            match[t]=v
            if v==u:break
            v,t=prev[v]
    assert set(match.values())==set(left) and len(match)==len(left)
    assert all(t in right and (t^v).bit_count()==1 for t,v in match.items())
    print(r,len(match),'maximum',1+len(right))

for r in range(5,19):
    A=cut(r)
    if r<7:
        best=0
        for n in range(len(A),0,-1):
            if any(all((a^b).bit_count()>=2 for a,b in combinations(S,2)) for S in combinations(A,n)):
                best=n
                break
        assert best==[2,10][r-5]
        print(r,'maximum',best)
    else:saturate(r,A)
