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
def units(w,rows):
    rows=rows[:]
    while rows:
        opts=[(len(r),i,j) for i,r in enumerate(rows) for j in r if abs(r[j])==1]
        if not opts:break
        _,i,k=min(opts)
        r=rows.pop(i)
        d=r.pop(k)
        for s in rows:
            if k not in s:continue
            a=s.pop(k)*d
            for j,b in r.items():
                s[j]=s.get(j,0)-a*b
                if not s[j]:del s[j]
        rows=[s for s in rows if s]
        w-=1
    return w,rows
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
def example(eq,v,D):
    s,e,c,w,r,t=links(D,v,eq,False)
    assert s<=4*len(v)+22*len(eq)
    assert w-rank(r,10007)==w-rank(r,0)
    return s,e,c,w-rank(r,0)
res=[example(eq,v,D) for eq,v,D in [([[1,2,3]],[1,2,4],7),([[1,1,-2],[2,2,-3],[-3,-3,3]],[1,2,4],4),([[1,-1,2],[2,3,-3]],[1,0,2,3],5),([[1,-2,3],[-1,2,4],[3,4,-5]],[2,2,0,0,0],5)]]
for D in (7,113,1009):
    v=[1];eq=[]
    h=times(v,eq,D,1)
    times(v,eq,D-2,1)
    eq.append([h,-h,-h])
    res.append(example(eq,v,D))
assert res==[(32,73,148,2),(73,167,340,0),(57,130,264,3),(80,183,372,2),(200,456,928,0),(525,1197,2436,0),(825,1881,3828,0)]
print("Side, edges, cells, rational nullity",res)
total=0
for d in list(range(2,65))+[97,127,257,997,1009,65537,1000003]:
    v=[1];eq=[]
    if d==2:eq.append([1,1])
    else:
        h=times(v,eq,d-2,1)
        eq.append([h,1,1])
    s,e,c,w,r,inside=links(d,v,eq,False)
    assert inside
    width,rows=units(w,r)
    assert width==1 and gcd(*(abs(a) for row in rows for a in row.values()))==d,(d,width,rows)
    if d==65537:assert (2*s+3,c)==(1551,3592)
    total+=c
assert total==65910
print("70 one-column residual gcd tests passed for",total,"allowed cells.")
