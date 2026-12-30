"""Initial phases, orbit incidence and full triple parity test for seven sites."""
from itertools import product
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')
sites=tuple(1<<i for i in range(7))
light=[x for x in range(128)if x.bit_count()<=3]
triples=[x for x in light if x.bit_count()==3]
def act(x,a,b):
    return sum(sites[(a*i+b)%7]for i,u in enumerate(sites) if u&x)
rep={x:min(act(x,1,b) for b in range(7))for x in light}
ids=sorted(set(rep.values()))
assert ids==[0,1,3,5,7,9,11,13,19,21]
labels={x:ids.index(rep[x])for x in light}
E=[[(x,x+b)for x in light if x.bit_count()<=2 and not x&b]for b in sites]
B=[[(x,127-b-x)for x in triples if not x&b and x<127-b-x]for b in sites]
assert all(len(u)==22 for u in E)and all(len(u)==10 for u in B)
for row in E:
    parents={k:[]for k in (7,11,13,19,21)}
    for x,y in row:
        if y.bit_count()==3:parents[rep[y]].append(rep[x])
    assert list(map(sorted,parents.values()))==[[3,3,5],[3,5,9],[3,5,9],[3,9,9],[5,5,9]]
initial=set()
terms=Counter((labels[x],labels[y])for x,y in E[0])
for digits in product(range(4),repeat=9):
    h=(0,)+digits
    counts=[0]*4
    for (x,y),n in terms.items():counts[(h[y]-h[x])%4]+=n
    if counts[0]-counts[2]==counts[1]-counts[3]==10:initial.add(h)
assert len(initial)==24
print('Cyclic assignments',len(initial))
def sums(ws):
    r=[0]
    for v in ws:r+=[x+v for x in r]
    return r
for seed,number,count in [('0010201110',6,2048),('0010211111',6,3572),('0011102111',12,0)]:
    h={x:int(seed[labels[x]]) for x in light}
    group=set()
    for a in range(1,7):
        z=tuple(h[act(x,a,0)] for x in ids)
        group.add(z)
        group.add(tuple((x.bit_count()-t)%4 for x,t in zip(ids,z)))
    assert len(group)==number and group<=initial
    initial-=group
    adj={x:set()for x in light}
    for row in E:
        hist=Counter((h[y]-h[x])%4 for x,y in row)
        assert hist=={0:11,1:10,2:1}
        for x,y in row:
            if (h[y]-h[x])%4==1:adj[x].add(y);adj[y].add(x)
    parent={}
    for x in light:
        if x in parent:continue
        q=[x]
        parent[x]=x
        for y in q:
            for k in adj[y]:
                if k not in parent:q.append(k);parent[k]=x
    npos=[]
    for row in E:
        endpoints=[frozenset((parent[x],parent[y]))for x,y in row if (h[y]-h[x])%4==2]
        npos.append(sum(h[x]==h[y] and frozenset((parent[x],parent[y]))==endpoints[0] for x,y in row))
    assert min(npos)>=2
    if count:assert all(h[act(x,-1,0)]==h[x] for x in light)
    weight=dict.fromkeys(triples,0)
    target=0
    maxdigit=0
    order=sorted(triples,key=rep.get)
    for i,row in enumerate(B):
        incidence=Counter()
        for x,y in row:
            t=(h[x]+h[y])%4
            c=(-1 if t>=2 else 1)*(64**(2*i+t%2))
            target+=c
            weight[x]+=c
            weight[y]+=c
            for u in (x,y):incidence[t%2,order.index(u)%2]+=1
        maxdigit=max(maxdigit,max(incidence.values()))
    assert maxdigit<=10
    first=Counter(sums([weight[t]for t in triples[:17]]))
    hits=sum(first[target-k]for k in sums([weight[t]for t in triples[17:]]))
    assert hits==count
    print(seed,'orbit',number,'incident real counts',*npos,'parities',hits,'largest partial dimension',maxdigit)
assert not initial
