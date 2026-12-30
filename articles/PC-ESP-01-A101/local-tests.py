"""Search all sums in 28 comparison coordinates and check the forced-row condition."""
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import defaultdict, Counter
from math import factorial
from hashlib import sha256

pairs=list(combinations(range(8),2))
Y=[2 if i//2==j//2 else ((1,3),(0,1))[i%2][j%2] for i,j in pairs]
def pack(a):
    return sum(x<<(4*j) for j,x in enumerate(a))
def vector(t):
    return tuple(int(t.index(i)<t.index(j)) for i,j in pairs)
def sliced(row):
    flags=dict(zip(pairs,row))
    a=[]
    for x,y in combinations(range(0,8,2),2):
        k=flags[x,y+1]
        a.extend([flags[x+1,y],flags[x,x+1]+flags[x+1,y+1]-k,flags[x,y]+flags[y,y+1]-k])
    assert all(x in (0,1) for x in a)
    return sum(v<<i for i,v in enumerate(a))
groups=defaultdict(list)
values={}
coords={}
for t in permutations(range(8)):
    v=vector(t)
    c=pack(v)
    coords[c]=v
    values[c]=t
    groups[sliced(v)].append(c)
assert len(values)==factorial(8) and len(groups[0])==16
sets=[{sum(t):t for t in combinations_with_replacement(groups[0],n)} for n in range(6)]
assert len(sets[2])==136 and pack(Y) not in sets[4]
def solve(m,u,r):
    if not m:return sets[r].get(u)
    if not r or u<0:return None
    for y in groups.get(m,()):
        if u-y in sets[r-1]:return (y,)+sets[r-1][u-y]
    if r==1:return None
    # Select the greatest active slack and enumerate possible partners in decreasing submask order.
    high=1<<(m.bit_length()-1)
    tail=m^high
    if not tail:return None
    sub=(tail-1)&tail
    while True:
        for y in groups.get(high|sub,()):
            sol=solve(tail^sub,u-y,r-1)
            if sol is not None:return (y,)+sol
        if not sub:break
        sub=(sub-1)&tail
    return None
receipt=sha256()
count=0
for m,orders in groups.items():
    for x in orders:
        out=solve(m,x+pack(Y),5)
        assert out is not None and len(out)==5
        assert all(sum(coords[y][j] for y in out)==v+Y[j] for j,v in enumerate(coords[x]))
        receipt.update(bytes(values[x]))
        for y in out:receipt.update(bytes(values[y]))
        count+=1
assert count==40320
print("Verified",count,"five-order witnesses. SHA-256 of concatenated permutations",receipt.hexdigest())
mask={sum(row[2*i,2*i+1]<<i for i in range(4)):values[x] for x in groups[0] for row in [dict(zip(pairs,coords[x]))]}
assert len(mask)==16
prefixes=[mask[v][:h] for v,h in zip([0,3,5,6,9,10,12,15],[0,0,0,5,0,5,6,8])]
assert [sum(k in a for a in prefixes) for k in range(8)]==[2,4,4,2,4,2,4,2]
assert all(sum(vector(mask[v])[i] for v in [0,3,5,6,9,10,12,15])==2*y for i,y in enumerate(Y))
assert all(sum(mask[v].index(a)<mask[v].index(1) for a in [3,5,7])>=2 for v in [0,1,2,4,8,15])
print("All eight prefixes and six possible mask inequalities passed.")


def obstruction(t):
    seen=Counter()
    for v,i,j,d in product(range(8),range(t),range(t),range(2)):
        s,k=divmod(i+j+d,t)
        row=[(0,(v-v%2)//2,i),(1,((v-1)%8)//2,j),(2,v%4,k)]
        if s:row.append((3,0,0))
        for m in range(3):seen.update(combinations(row,m))
    assert all(not (n%2) for n in seen.values())
    assert all(n==2 for p,n in seen.items() if len(p)==2 and p[1][0]!=3)
    assert seen[()]==16*t*t
    print("height",seen[()]//2)
def relation(L):
    edges={}
    total=Counter()
    pivots={}
    def face(a,b,c,w):
        vector=0
        for x,y in ((a,b),(b,c),(c,a)):
            k=min(x,y),max(x,y)
            if k not in edges:edges[k]=len(edges)
            vector^=1<<edges[k]
            total[k]+=w if x<y else -w
        while vector:
            i=vector.bit_length()
            if i not in pivots:
                pivots[i]=vector
                break
            vector^=pivots[i]
        return 3*abs(w)
    val=face(0,1,2,1)+face(9*L,9*L+1,9*L+2,-2**L)
    for h in range(L):
        u=[9*h+j%3 for j in range(9)]
        y=[9*h+3+j%6 for j in range(9)]
        z=[9*(h+1)+j%3 for j in range(9)]
        for j in range(6):
            val+=face(u[j//2],y[j],y[j+1],2**h)
            if j%2:val+=face(u[j//2],y[j+1],u[j//2+1],2**h)
            val+=face(y[j],y[j+1],z[j+1],-2**h)
            val+=face(y[j],z[j+1],z[j],-2**h)
    assert not any(total.values()) and len(edges)==30*L+3 and len(pivots)==21*L+1
    assert val==66*2**L-60
    print("length, rank and degree",L,len(pivots),val)
for t in (1,2,3,5,11):obstruction(t)
for l in (1,2,3,6):relation(l)
