"""Specialization vectors and three bitsets of assigned vertices."""
import json
from pathlib import Path
from itertools import product, combinations
def need(test):
    if not test:raise ValueError("certificate")
rec=json.loads((Path(__file__).parent/'code'/'schur-tree.json').read_bytes())
ks=range(3,8)
V=[]
for a,b,c,d in product(range(2),range(-3,4),range(-3,4),range(-3,4)):
    u=tuple(((a*j+b)*j+c)*j+d for j in ks)
    if all(1<=x<=j*(j+1)*(j+2)-2 for x,j in zip(u,ks)):V.append(u)
V.sort(key=lambda u:u[-1])
idx={v:i for i,v in enumerate(V)}
need(len(idx)==len({v[-1] for v in V})==rec['vertices']==463)
E=set()
for i,p in enumerate(V):
    if p[3]-3*p[2]+3*p[1]-p[0]:continue
    shift=tuple((j-1)*x for j,x in zip(ks,p))
    for j,q in enumerate(V):
        if any(x==y for x,y in zip(p,q)):continue
        z=tuple(x+y for x,y in zip(shift,q))
        if z in idx:E.add(tuple(sorted((i,j,idx[z]))))
need(len(E)==rec['edges']==6837)
rows=[{}for p in V]
for e in E:
    for i,j in combinations(e,2):
        k=sum(e)-i-j
        rows[i][j]=rows[j][i]=rows[i].get(j,0)|(1<<k)
proof=iter(rec['proof'])
full=(1<<len(V))-1
leaves=visited=0
def visit(have,no,next_color,assignment):
    global visited,leaves
    visited+=1
    pivot=next(proof)
    unused=full^(have[0]|have[1]|have[2])
    stack=[] if assignment is None else [assignment]
    while stack:
        x,c=stack.pop()
        bit=1<<x
        if not unused&bit:
            if have[c]&bit:continue
            break
        if no[c]&bit:break
        hit=0
        for y,d in rows[x].items():
            if have[c]>>y&1:hit|=d
        have[c]|=bit
        unused^=bit
        if hit&have[c]:break
        new=hit&unused&~no[c]
        no[c]|=new
        a,b=(c+1)%3,(c+2)%3
        if new&no[a]&no[b]:break
        for t,u in [(a,b),(b,a)]:
            m=new&no[t]
            while m:
                v=m&-m
                stack.append((v.bit_length()-1,u))
                m-=v
    else:
        need(0<=pivot<len(V) and unused>>pivot&1)
        options=[c for c in range(3) if not (no[c]>>pivot&1)]
        need(len(options)>=2)
        if next_color<=1:
            need(no[1]==no[2] and have[1]==have[2]==0)
        for c in options:
            if c<=next_color:
                visit(have.copy(),no.copy(),max(next_color,c+1),(pivot,c))
        return
    need(pivot==-1)
    leaves+=1
visit([0]*3,[0]*3,0,None)
need(next(proof,None)==None and visited==rec['nodes']==24972 and leaves==12508)
print("Vertices",len(V),"edges",len(E),"records",visited,"contradictions",leaves)
