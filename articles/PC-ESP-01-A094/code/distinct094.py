"""Independent search for the distinct-input obstruction. No certificate file."""
from itertools import product
from collections import Counter

N = lambda x: x*(x+1)*(x+2)-2
xs = range(3,8)
points = []
for c in product(range(2), *[range(-3,4)]*3):
    w = tuple(sum(a*x**(3-i) for i,a in enumerate(c)) for x in xs)
    if all(1<=v<=N(x) for x,v in zip(xs,w)):
        points.append(w)
points.sort(key=lambda w:w[4])
idx = {w:j for j,w in enumerate(points)}
n = len(idx)
assert len(points)==n==463
hits = []
for i,p in enumerate(points):
    for j,q in enumerate(points):
        if any(a==b for a,b in zip(p,q)):
            continue
        key = tuple((x-1)*a+b for x,a,b in zip(xs,p,q))
        if key in idx:
            k = idx[key]
            assert k>max(i,j)
            hits.append(tuple(sorted((i,j,k))))
assert len(hits)==6837
links = [[] for _ in points]
for a,b,c in set(hits):
    for t,u,v in [(a,b,c),(b,c,a),(c,a,b)]:
        links[t].append((u,v))
order = sorted(range(n),key=lambda i:-len(links[i]))
history = Counter()
def assign(t,bit,domains):
    todo=[(t,bit)]
    while todo:
        t,bit=todo.pop()
        if not domains[t]&bit:return False
        domains[t]=bit
        for a,b in links[t]:
            if not domains[a]&domains[b]&bit:continue
            if domains[b]==bit:a,b=b,a
            if domains[a]!=bit:continue
            if domains[b]==bit:return False
            domains[b]^=bit
            if domains[b] in (1,2,4):todo.append((b,domains[b]))
    return True

def refute(dom,depth):
    # Only the root color is fixed. Every later branch uses all remaining colors.
    pivot=None
    top=-1
    for i in order:
        a=dom[i]
        if a in (1,2,4):continue
        w=0
        for j,k in links[i]:
            b,c=dom[j],dom[k]
            if not a&b&c:continue
            if b in (1,2,4):w+=2 if c==7 else 5
            elif c in (1,2,4):w+=2 if b==7 else 5
        score=(100*w+2*len(links[i]))*(1 if a==7 else 5)
        if score>top:top,pivot=score,i
    if pivot is None:
        assert not any(dom[a]==dom[b]==dom[c] for a,b,c in hits)
        raise ValueError('A proper coloring exists')
    history['internal']+=1
    history['depth']=max(history['depth'],depth+1)
    for color in (1,2,4) if depth else (1,):
        if dom[pivot]&color:
            step=dom[:]
            if assign(pivot,color,step):refute(step,depth+1)
            else:history['contradictions']+=1

print('Vertices, ordered identities, distinct unordered edges:',n,len(hits),len(set(hits)),flush=True)
refute([7]*n,0)
print('All branches closed.',dict(history))
assert history==Counter({'internal':38219,'depth':54,'contradictions':38242})
