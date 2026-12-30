"""Independent face/rank check using exact spanning-tree edge equations.

P13 and Q are from AE Studio, iis:2612.01589, Tables 2 and 1 (base).
P31 is their lift. The other inequalities are given in this article.
"""
from fractions import Fraction as R
from itertools import combinations

P13=[[-15,7,-31,0,1],[-14,0,7,14,0],[-7,0,-28,28,0],[18,21,5,-42,3],[18,21,19,-56,3],[0,-7,-14,28,0],[0,-21,7,28,0],[0,-21,35,0,0]]
Q=[[-1,0,0,0,0],[1,0,0,0,1],[0,-1,0,0,0],[0,1,0,0,1],[0,0,1,-1,0],[-2,-1,2,-1,0],[2,1,2,1,12],[3,-1,1,1,10],[0,0,-1,0,0]]
P31=[[-1,0,0,0,0,0],[1,0,0,0,0,1],[0,-1,0,0,0,0],[0,1,0,0,0,1],[0,0,1,-1,0,0],[-2,-1,2,-1,0,0],[2,1,2,1,0,12],[3,-1,1,1,0,10],[0,0,-1,0,0,0],[0,0,0,0,-1,0],[1,1,0,-1,1,2]]
B=[[-1,0,0,0,0],[1,0,0,0,1],[0,-1,0,0,0],[0,1,0,0,1],[-1,1,2,-9,0],[-2,-1,2,-1,0],[-1,1,2,1,12],[4,-4,3,1,12],[0,0,-1,0,0],[0,-1,1,0,2]]

def check(t):
    if not t:
        raise ArithmeticError("failed polytope check")

def reduce_rows(M):
    piv={}
    for row in M:
        a=list(map(R,row))
        for j,h in piv.items():
            if a[j]:
                c=a[j]
                a=[v-c*x for v,x in zip(a,h)]
        j=next((j for j,x in enumerate(a) if x),None)
        if j is None:
            continue
        v=a[j]
        a=[x/v for x in a]
        for k,h in piv.items():
            if h[j]:
                piv[k]=[x-h[j]*y for x,y in zip(h,a)]
        piv[j]=a
    return piv

def dot(a,z):
    return sum(x*y for x,y in zip(a,z))

def normdim(points):
    return len(reduce_rows([list(v)+[1] for v in points]))-1

def vertices(A):
    d=len(A[0])-1
    ns=[r[:-1] for r in A]
    check(len(reduce_rows(ns))==d)
    for rows in combinations(ns,d-1):
        m=reduce_rows(rows)
        if len(m)!=d-1:
            continue
        j=next(i for i in range(d) if i not in m)
        w=[1 if i==j else -m[i][j] for i in range(d)]
        z=[dot(t,w) for t in ns]
        check(min(z)<0<max(z))
    V=set()
    for rows in combinations(A,d):
        m=reduce_rows(rows)
        if len(m)!=d or d in m:
            continue
        x=tuple(m[i][d] for i in range(d))
        if all(dot(a,x)<=a[d] for a in A):
            V.add(x)
    check(normdim(V)==d)
    return sorted(V)

def lattice(A,V):
    d=len(V[0])
    faces={frozenset(range(len(V)))}
    for a in A:
        tight=frozenset(i for i,v in enumerate(V) if dot(a,v)==a[-1])
        check(normdim([V[j] for j in tight])==d-1)
        faces.update([F&tight for F in faces if F&tight])
    G=[[] for _ in range(d+1)]
    for f in faces:
        G[normdim([V[i] for i in f])].append(f)
    check(len(G[-2])==len(A) and len(G[0])==len(V))
    return G

def delta(V,G,f):
    # One unknown scalar per edge. Integrate from one fixed vertex.
    E=sorted(tuple(sorted(e)) for e in G[1] if e<=f)
    n=len(E)
    d=len(V[0])
    at={min(f):[[R(0)]*n for j in range(d)]}
    while len(at)<len(f):
        before=len(at)
        for i,(x,y) in enumerate(E):
            if (x in at)==(y in at):
                continue
            if y in at:
                x,y=y,x
            at[y]=[row.copy() for row in at[x]]
            for j in range(d):
                at[y][j][i]+=V[y][j]-V[x][j]
        check(len(at)>before)
    M=[]
    for i,(x,y) in enumerate(E):
        for j in range(d):
            a=[p-q for p,q in zip(at[y][j],at[x][j])]
            a[i]-=V[y][j]-V[x][j]
            if any(a):
                M.append(a)
    return n-len(reduce_rows(M))

def study(label,A):
    V=vertices(A)
    G=lattice(A,V)
    count=[]
    for layer in G[2:]:
        vals=[delta(V,G,f) for f in layer]
        check(min(vals)>0)
        count.append(vals.count(1))
    fv=list(map(len,G[:-1]))
    print(label,fv,"indecomposable counts from dimension two:",count,flush=True)
    check(count[0]>0 and not count[1] and all(count[2:]))
    return V,G,fv,count

def lift(A,k):
    return [r[:-1]+[0,r[-1]] for r in A]+[[0]*(len(A[0])-1)+[-1,0],A[k][:-1]+[1,A[k][-1]]]

check(study("P13",P13)[2:]==([13,29,24,8],[10,0,1]))
check(study("P31",P31)[2:]==([31,87,94,47,11],[20,0,2,1]))
V,G,fv,c=study("Q",Q)
check(fv==[16,36,29,9])
v=V.index((1,1,0,0))
w=V.index((1,0,0,7))
check(all(len(f)>3 or not f.intersection({v,w}) for f in G[2]))
check(frozenset((v,w)) not in G[1])
print("Q has two nonadjacent vertices outside every triangle.")
V,G,fv,c=study("B",B)
F={i for i,x in enumerate(V) if dot(B[4],x)==B[4][-1]}
check(len(F)==7 and all(len(t)!=3 or not F&t or t<=F for t in G[2]))
print("Facet size",len(F),"and no split triangle.")
D=lift(B,4)
# The original facet inequality is redundant after lifting.
D.pop(4)
check(study("D",D)[2][0]==29)

# Starting graph for the indefinite iteration. Mask bits mark tight rows.
E=[[-1,0,0,0,0],[1,0,0,0,1],[0,-1,0,0,0],[0,1,0,0,1],[0,0,0,-5,0],[-5,-1,2,-1,0],[2,1,2,1,12],[3,-3,3,1,12],[0,0,-1,0,0],[0,-2,1,0,1]]
V,G,fv,c=study("E",E)
def mask(x):
    return sum(1<<i for i,a in enumerate(E) if dot(a,x)==a[-1])
R={mask(x):i for i,x in enumerate(V)}
check(len(V)==19)
clean=[329,646,278,282]
C={R[v] for v in clean}
check(all(not C&t for t in G[2] if len(t)==3))
check([f for f in G[1] if f<=C]==[frozenset([R[278],R[282]])])
print("On masks 329,646,278,282 only 278 and 282 are adjacent. No incident triangle.")
