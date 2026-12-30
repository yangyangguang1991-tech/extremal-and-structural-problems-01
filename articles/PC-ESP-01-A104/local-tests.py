"""Build ternary tables from signed occurrences and eliminate two-cell rows first."""
from collections import Counter,defaultdict
from fractions import Fraction
from math import gcd
def links(D,numbers,eq,optimized):
    palette=[]
    side=[]
    connections=[]
    edges={}
    def fresh(h,C=(0,1,2)):
        palette.append(set(C));side.append(h)
        return len(side)-1
    def edge(x,y,u):
        assert side[x]!=side[y]
        k=tuple(sorted((x,y)))
        assert k not in edges
        edges[k]=u
    ports=defaultdict(list)
    def val(z):return numbers[z-1] if z>0 else D-numbers[-1-z]
    def put(v,t,h):ports[abs(h)].append((v,t,h))
    for row in eq:
        assert sum(map(val,row))==D
        if len(row)==2:
            a=[fresh(h,(0,1)) for h in range(2)]
            for z in row:put(a,0,z)
        else:
            i,j,k=row
            p=[fresh(h) for h in (0,1)]
            q=[fresh(h) for h in (1,0)]
            for u,v in zip(p,q):edge(u,v,[val(k),val(i),val(j)])
            put(p,0,i);put(q,1,j);put(q,0,-k);put(p,2,-j)
    for m in range(1,len(numbers)+1):
        L=ports[m]
        need=[sum(c==j for v,c,h in L) for j in range(3)]
        size=max(1,len(L)-1,*need) if optimized else 1+len(L)
        v=[fresh(j%2) for j in range(2*size)]
        internal=[]
        if not L or not optimized:
            internal=[(v[0],v[1],j) for j in range(3)]
            for l,(_,c,_) in enumerate(L,1):
                i=max(i for i,s in enumerate(internal) if s[2]!=c)
                a,b,f=internal.pop(i)
                g,h=v[2*l:2*l+2]
                internal.extend([(a,h,f),(g,h,3-c-f),(g,b,f)])
        else:
            rem=[size-n for n in need]
            prev=-1
            for l in range(sum(rem)):
                c=max((j for j in range(3) if j!=prev),key=lambda j:(rem[j],j))
                assert rem[c]>0
                internal.append((v[l],v[(l+1)%len(v)],c))
                rem[c]-=1;prev=c
        slots={(a,t) for a in v for t in range(3)}
        for a,b,t in internal:
            slots.remove((a,t));slots.remove((b,t))
            connections.append((a,b,t,val(m)))
        avail=defaultdict(list)
        for a,t in sorted(slots):avail[t,side[a]].append(a)
        for ends,t,h in L:
            for a in ends:
                b=avail[t,side[a]^int(h>0)].pop()
                connections.append((a,b,t,val(h)))
        assert not any(avail.values())
    for a,b,t,v in connections:
        s=(t+1)%3
        mid=[fresh(1-side[a],(t,s))]
        if side[a]!=side[b]:mid.append(fresh(side[a],(t,s)))
        for j,z in enumerate(mid+[b]):
            col=[0,0,0]
            col[t]=v if not j%2 else D-v
            col[s]=D-col[t]
            edge(a,z,col)
            a=z
    # Only the bipartition, palettes and weighted edges are read below.
    rows=defaultdict(list)
    sums=Counter()
    cells=0
    for (x,y),w in edges.items():
        assert sum(w)==D and min(w)>=0
        for t,u in enumerate(w):
            if t not in palette[x]&palette[y]:
                assert not u
                continue
            for key in [(0,x,y),(1,x,t),(1,y,t)]:
                rows[key].append(cells)
                sums[key]+=u
            cells+=1
    assert all(s==D for s in sums.values()) and len(rows)==len(edges)+sum(map(len,palette))
    assert side.count(0)==side.count(1) and max(map(len,rows.values()))<=3
    # A two-cell equation leaves opposite signs on its two variables.
    adj=[[] for _ in range(cells)]
    for r in rows.values():
        if len(r)==2:
            a,b=r
            adj[a].append(b);adj[b].append(a)
    part={}
    signs={}
    reduced=[]
    width=0
    for x in range(cells):
        if x in part:continue
        part[x]=width;signs[x]=1
        Q=[x]
        for v in Q:
            for y in adj[v]:
                if y not in part:
                    part[y]=width;signs[y]=-signs[v];Q.append(y)
        width+=1
    for row in rows.values():
        c=Counter()
        for j in row:c[part[j]]+=signs[j]
        if any(c.values()):reduced.append({j:t for j,t in c.items() if t})
    return (side.count(0),len(edges),cells,width,reduced,all(w[t] for (a,b),w in edges.items() for t in palette[a]&palette[b]))
def rank(rows,p):
    piv={}
    for row in rows:
        r={i:(n%p if p else Fraction(n)) for i,n in row.items() if (n%p if p else n)}
        while r:
            i=min(r)
            if i not in piv:
                piv[i]=r;break
            s=piv[i]
            a=r[i]*pow(s[i],-1,p) if p else r[i]/s[i]
            for j,b in s.items():
                r[j]=r.get(j,0)-a*b
                if p:r[j]%=p
                if not r[j]:del r[j]
    return len(piv)
def times(v,eq,a,i):
    base=i
    for x in bin(a)[3:]:
        v.append(v[i-1]*2)
        eq.append([i,i,-len(v)]);i=len(v)
        if x=='1':
            v.append(v[i-1]+v[base-1])
            eq.append([i,base,-len(v)]);i=len(v)
    return i
def check(v,D,eq):
    cols=[]
    for optimized in (False,True):
        s,e,c,w,r,t=links(D,v,eq,optimized)
        assert w-rank(r,1009)==w-rank(r,0)
        cols.append((s,c,w-rank(r,0)))
    return cols
for a,b,n,m,A,B in [(1,2,74,54,344,254),(1,3,99,75,460,352),(2,5,149,113,692,530),(7,17,274,206,1272,966),(43,97,449,333,2084,1562),(32768,65537,849,589,3940,2770)]:
    v=[0,1]
    eq=[[1,1,-1]]
    i=times(v,eq,b,2)
    eq.append([i,1,1])
    j=times(v,eq,a,2)
    assert v[j-1]==a
    pairs=check(v,b,eq)
    assert pairs==[(n,A,0),(m,B,0)],pairs
    print(a,b,pairs)
assert check([1,1,1],3,[[1,2,3]])[1]==(16,76,2)
seed=127
def sample():
    global seed
    seed=(1664525*seed+1013904223)%2**32
    return (1,2,3,4,5,6,-1,-2,-3,-4,-5,-6)[(seed>>8)%12]
cnt=[0,0]
dimensions=[]
for j in range(120):
    eq=[]
    while len(eq)<j%11:
        e=[sample() for _ in range(3)]
        if sum(x if x>0 else 11+x for x in e)==11:eq.append(e)
    mat=[{i:e.count(i)-e.count(-i) for i in range(1,7)} for e in eq]
    d=6-rank(mat,0)
    dimensions.append(d)
    for i,(s,c,k) in enumerate(check(list(range(1,7)),11,eq)):
        cnt[i]+=c
        assert k==d
assert cnt==[68842,51688] and min(dimensions)==0 and max(dimensions)==6
print("120 systems. Cells per construction",cnt,"dimensions",sorted(Counter(dimensions).items()))
