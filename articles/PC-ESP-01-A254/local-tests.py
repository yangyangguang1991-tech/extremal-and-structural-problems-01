"""Exact face enumeration from homogeneous minors and local support relations."""
from fractions import Fraction as F
from math import gcd
from itertools import combinations
from functools import cache

P13=[[-15,7,-31,0,1],[-14,0,7,14,0],[-7,0,-28,28,0],[18,21,5,-42,3],[18,21,19,-56,3],[0,-7,-14,28,0],[0,-21,7,28,0],[0,-21,35,0,0]]
B=[[-1,0,0,0,0],[1,0,0,0,1],[0,-1,0,0,0],[0,1,0,0,1],[-1,1,2,-9,0],[-2,-1,2,-1,0],[-1,1,2,1,12],[4,-4,3,1,12],[0,0,-1,0,0],[0,-1,1,0,2]]
E=B.copy()
E[4:8]=[[0,0,0,-5,0],[-5,-1,2,-1,0],[2,1,2,1,12],[3,-3,3,1,12]]
E[9]=[0,-2,1,0,1]
Q=B[:-1]
Q[4]=[0,0,1,-1,0]
Q[6:8]=[[2,1,2,1,12],[3,-1,1,1,10]]
def lift(A,H):
    return [r[:-1]+[0,r[-1]] for r in A]+[[0]*(len(H)-1)+[-1,0],H[:-1]+[1,H[-1]]]
P31=lift(Q,[1,1,0,-1,2])
D=lift(B[:4]+B[5:],B[4])

@cache
def det(A):
    if not A:return 1
    return sum((-1)**j*x*det(tuple(r[:j]+r[j+1:] for r in A[1:])) for j,x in enumerate(A[0]) if x)
def perpendicular(A):
    return tuple((-1)**i*det(tuple(r[:i]+r[i+1:] for r in A)) for i in range(len(A)+1))
def dot(x,y):
    return sum(i*j for i,j in zip(x,y))
def rref(M,cut):
    # Eliminate only columns below cut, allowing arbitrary right sides.
    T=[list(map(F,row)) for row in M]
    i=0
    for j in range(cut):
        p=next((k for k in range(i,len(T)) if T[k][j]),None)
        if p is None:continue
        T[i],T[p]=T[p],T[i]
        T[i]=[a/T[i][j] for a in T[i]]
        for k in range(i+1,len(T)):
            if T[k][j]:T[k]=[a-T[k][j]*b for a,b in zip(T[k],T[i])]
        i+=1
    return i,[v[cut:] for v in T[i:]]

def examine(name,A,expected,needed):
    d=len(A[0])-1
    normal=[tuple(a[:-1]) for a in A]
    hyper=[tuple(a[:-1]+[-a[-1]]) for a in A]
    assert rref(normal,d)[0]==d
    for C in combinations(normal,d-1):
        v=perpendicular(C)
        if any(v):
            values=[dot(t,v) for t in normal]
            assert min(values)<0<max(values)
    V={}
    for C in combinations(hyper,d):
        v=perpendicular(C)
        if not v[-1]:continue
        m=gcd(*v)*(1 if v[-1]>0 else -1)
        v=tuple(i//m for i in v)
        s=[dot(a,v) for a in hyper]
        if max(s)<=0:
            mask=sum(1<<i for i,y in enumerate(s) if not y)
            assert V.setdefault(mask,v)==v
    assert rref(V.values(),d+1)[0]==d+1
    sets=[frozenset(w for w in V if w>>j&1) for j in range(len(A))]
    faces={frozenset(V)}
    for s in sets:faces|={s&f for f in faces}
    G=[[] for _ in range(d+1)]
    for face in faces:
        if face:G[rref((V[k] for k in face),d+1)[0]-1].append(face)
    assert list(map(len,G[:-1]))==expected and set(sets)==set(G[d-1])
    rigid=[]
    for dim in range(2,d+1):
        count=0
        for face in G[dim]:
            # Restrict supporting equations to the linear span of this face.
            base=V[min(face)]
            differences=[tuple(x*base[-1]-y*V[k][-1] for x,y in zip(V[k][:-1],base[:-1])) for k in face]
            basis=[]
            for r in differences:
                if rref(basis+[r],d)[0]>len(basis):basis.append(r)
            assert len(basis)==dim
            lower=[s for s in G[dim-1] if s<=face]
            rows=[]
            for i,Y in enumerate(lower):
                a=normal[next(j for j,S in enumerate(sets) if S&face==Y)]
                rows.append([dot(a,v) for v in basis]+[int(j==i) for j in range(len(lower))])
            constraints=[]
            for k in face:
                rank,eq=rref([r for r,Y in zip(rows,lower) if k in Y],dim)
                assert rank==dim
                constraints+=eq
            delta=len(lower)-rref(constraints,len(lower))[0]-dim
            assert delta>=1
            count+=delta==1
        rigid.append(count)
    print(name,expected,'rigid counts',rigid)
    assert rigid==needed
    tri=[f for f in G[2] if len(f)==3]
    if name=='B':
        assert len(sets[4])==7 and all(not f&sets[4] or f<=sets[4] for f in tri)
    if name=='D':
        assert [sum(sum(t<=F for t in tri)==i for F in G[3]) for i in range(4)]==[12,0,30,4]
    if name=='Q':
        a,b=[next(k for k,x in V.items() if x==v) for v in [(1,1,0,0,1),(1,0,0,7,1)]]
        assert not any({a,b}&t for t in tri) and {a,b} not in G[1]
    if name=='E':
        sub={329,646,278,282}
        assert sub<=V.keys() and not any(s&sub for s in tri)
        assert [s for s in G[1] if s<=sub]==[{278,282}]
    det.cache_clear()

examine('P13',P13,[13,29,24,8],[10,0,1])
examine('Q',Q,[16,36,29,9],[8,0,1])
examine('P31',P31,[31,87,94,47,11],[20,0,2,1])
examine('B',B,[18,41,33,10],[9,0,1])
examine('D',D,[29,82,90,46,11],[24,0,2,1])
examine('E',E,[19,43,34,10],[9,0,1])

# Three free copies of actual faces rotate through the lift.
active={329,646,278,282}
edges={frozenset((278,282))}
def step(zero):
    global active,edges
    assert zero<=active
    bad=zero.union(*(e for e in edges if e&zero))
    keep=active-bad
    edges={frozenset((v,b)for v in e) for e in edges if e<=keep for b in (0,1)}
    edges.update(frozenset(((v,0),(v,1))) for v in keep)
    active={(v,b) for v in keep for b in (0,1)}

step({329})
step({(646,0),(646,1)})
assert len(active)==8 and len(edges)==12
root=next(iter(active))
step({root})
leaves=[x for x,b in active if b==0 and sum((x,b) in e for e in edges)==2]
assert len(leaves)==3
step({(leaves[0],b) for b in (0,1)})
step({((leaves[1],b),j) for b in (0,1) for j in (0,1)})
assert len(active)==8 and len(edges)==12
print('Free cube recovered. Vertex sequence',19,37,72,143,284,564)
