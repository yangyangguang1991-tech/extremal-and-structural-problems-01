"""Rooted Ising fourth cumulants via a binomial transform. Python 3 and NumPy."""
import numpy as np
from math import comb
from itertools import permutations,product

def samples(m,links,perm,radix):
    # Pin the root positive. Even observables agree with their full expectations.
    word=np.arange(2**(4*m-1),dtype=np.int64)
    s=np.ones((4*m,len(word)),dtype=np.int64)
    s[1:]=1-2*((word[None,:]>>np.arange(4*m-1)[:,None])&1)
    index=np.zeros_like(word)
    for j,(u,v) in enumerate(links):
        for i in range(m):
            index+=(s[u*m+i]==s[v*m+perm[j][i]])*radix**j
    p,q,r=s.reshape(4,m,-1).sum(axis=1)[1:]
    powers,order=np.unique(index,return_inverse=True)
    out=[]
    for g in (np.ones_like(p),p,q,r,q*r,p*r,p*q,p*q*r):
        weights=np.zeros(len(powers),dtype=np.int64)
        np.add.at(weights,order.reshape(-1),g)
        take=weights!=0
        out.append((powers[take],weights[take]))
    return out

def pair(data,r):
    # Keep exponent digits of the six original edges separate.
    a=np.zeros(r**6,dtype=np.int64)
    b=np.zeros_like(a)
    for i,j,sgn in [(0,0,1),(1,4,1),(2,5,1),(3,6,1),(0,7,-1)]:
        ix,x=data[i]
        iy,y=data[j]
        np.add.at(b if i==j==0 else a, (ix[:,None]+iy).ravel(),(sgn*x[:,None]*y).ravel())
    return a,b
def polynomial(m,edges,P,base):
    r=2*m+3
    A,Z=pair(samples(m,edges,P,r),r)
    coeff=np.zeros_like(A)
    for sign,part,other in [(1,base[1],A),(-1,base[0],Z)]:
        loc=np.flatnonzero(other)
        for k in np.flatnonzero(part):
            coeff[k+loc]+=sign*part[k]*other[loc]
    # The unshifted absolute term sum is bounded from the number of spin states.
    assert 8*m**3*2**(6+2*(4*m-1))<2**53
    M=np.array([[comb(i,j) for j in range(r)] for i in range(r)],dtype=np.int64)
    scale=int(M.sum(axis=0).max())
    C=coeff.reshape((r,)*6)
    for _ in range(6):
        assert max(abs(int(C.min())),abs(int(C.max())))*scale<2**63
        C=(C.reshape(-1,r)@M).reshape((r,)*6)
        C=np.moveaxis(C,-1,0)
    assert C.min()>=0 and C.max()>0
    return int(np.count_nonzero(C)),int(C.max())

def rooted(m,g,P,E):
    # Compute canonical words by following the labeled tree in each ordering.
    arr=tuple(range(m))
    tree=((0,1),(0,2),(2,3)) if g else E[:3]
    forms=[]
    for tail in ([tuple(range(1,4))] if g else permutations([1,2,3])):
        rel=(0,)+tail
        for h,k in (product(range(2),repeat=2) if g else [(0,0)]):
            maps=[]
            for j,(u,v) in enumerate(E):
                if g:
                    t=3-j if h and j in [0,3] else 7-j if k and j in [2,5] else j
                    maps.append(P[t])
                else:
                    x,y=rel[u],rel[v]
                    q=P[E.index((min(x,y),max(x,y)))]
                    maps.append(q if x<y else tuple(q.index(a) for a in arr))
            for q in permutations(arr[1:]):
                labels={0:(0,)+q}
                for j,(u,v) in enumerate(tree):
                    labels[v]=tuple(maps[j][a] for a in labels[u])
                forms.append(tuple(tuple(labels[v].index(maps[j][a]) for a in labels[u]) for j,(u,v) in enumerate(E) if j>=3))
    return min(forms)
def enumerate_graph(m,g):
    edges=((0,1),(0,2),(2,3),(0,1),(1,3),(2,3)) if g else ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
    r=2*m+3
    base=pair(samples(1,edges,[(0,)]*6,r),r)
    states={}
    total=positive=peak=0
    for chords in product(permutations(range(m)),repeat=3):
        maps=(tuple(range(m)),)*3+chords
        adj=[set() for _ in range(4*m)]
        for (u,v),p in zip(edges,maps):
            for j,a in enumerate(p):
                adj[u*m+j].add(v*m+a)
                adj[v*m+a].add(u*m+j)
        done=set()
        todo=[0]
        while todo:
            k=todo.pop()
            if k not in done:
                done.add(k)
                todo.extend(adj[k]-done)
        if len(done)!=4*m:continue
        key=rooted(m,g,maps,edges)
        count,high=polynomial(m,edges,maps,base)
        if key in states:assert states[key]==(count,high)
        states[key]=count,high
        total+=1
        positive+=count
        peak=max(high,peak)
    return total,positive,peak,len(states),sum(c for c,h in states.values())
claims=[(7,674412,3225875456,3,296828),(7,649116,4040234496,4,364996),(194,94074104,61439164339200,25,12162693),(194,91611872,84602583948800,37,17328010)]
for j,(m,g) in enumerate(product([2,3],[0,1])):
    row=enumerate_graph(m,g)
    print(m,'D' if g else 'K4',*row,flush=True)
    assert row==claims[j]
print('All 402 connected cases checked separately')
