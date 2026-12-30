"""Independent interpolation-fan and circuit reconstruction, no Gale nonnegative basis enumeration."""
import itertools as it, math,json
from fractions import Fraction as Q
from pathlib import Path
P=Path(__file__).parent
def primitive(a,orient=False):
    d=math.lcm(*(x.denominator for x in map(Q,a)))
    v=[int(Q(x)*d)for x in a];g=math.gcd(*v)
    if not g:return tuple(v)
    v=[x//g for x in v]
    if orient and next(x for x in v if x)<0:v=[-x for x in v]
    return tuple(v)
def echelon(A,n):
    piv={}
    for a in A:
        a=list(a)
        for j in range(n):
            x=a[j]
            if not x:continue
            if j not in piv:
                g=math.gcd(*a);a=[z//g for z in a]
                piv[j]=a;break
            row=piv[j];q=row[j];a=[q*u-x*v for u,v in zip(a,row)];g=math.gcd(*a)
            if g:a=[u//g for u in a]
    return piv
def null1(A,n):
    piv=echelon(A,n)
    if len(piv)!=n-1:return None
    v=[Q(0)]*n
    f=next(i for i in range(n)if i not in piv);v[f]=Q(1)
    for i in sorted(piv,reverse=True):
        a=piv[i];v[i]=-sum((a[j]*v[j] for j in range(i+1,n)), Q(0))/a[i]
    return primitive(v)
def row_basis(mask):
    a=[[1,int(i//3==1),int(i//3==2),int(i%3==1),int(i%3==2)]for i in mask]
    return len(echelon(a,5))==5
# Separate graph tree interpolation with potentials. Every 5-cell spanning basis is a spanning tree in K3,3.
# u_ij=s_i+t_j. Pin s_0=0, solve s_i+t_j=h_ij along a tree.
def tree_map(E):
    # Keep symbolic coefficients over four gauge coordinates h_11,h_12,h_21,h_22.
    z=(0,0,0,0);h=[z]*9
    for i,k in enumerate([4,5,7,8]):h[k]=tuple(int(i==j)for j in range(4))
    s=[None]*3;t=[None]*3;s[0]=z
    for _ in range(6):
        for e in E:
            i,j=divmod(e,3)
            if s[i]is not None:t[j]=tuple(x-y for x,y in zip(h[e],s[i]))
            elif t[j]is not None:s[i]=tuple(x-y for x,y in zip(h[e],t[j]))
    if None in s or None in t:return None
    U=[tuple(x+y for x,y in zip(s[i],t[j]))for i in range(3)for j in range(3)]
    assert all(U[x]==h[x]for x in E)
    C=[tuple(x-y for x,y in zip(h[i],U[i]))for i in range(9)]
    return U,C
bases=[];H=set()
for E in it.combinations(range(9),5):
    T=tree_map(E)
    assert (T is not None)==row_basis(E)
    if T is None:continue
    U,C=T;bases.append((U,C))
    H|={primitive(c,True)for c in C if any(c)}
assert len(bases)==81 and len(H)==15
H=sorted(H);candidates=set()
for A in it.combinations(H,3):
    r=null1(A,4)
    if r:candidates.add(r);candidates.add(tuple(-x for x in r))
assert len(candidates)==78
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def lower(r):
    cells={}
    for U,C in bases:
        z=tuple(dot(c,r)for c in C)
        if min(z)<0:continue
        plane=tuple(dot(u,r)for u in U)
        cells[plane]=tuple(i for i,x in enumerate(z)if x==0)
    return cells
rays=[]
for r in candidates:
    cells=lower(r);constraints=[]
    # A height perturbation lies in the affine span of every cell. Interpolate on
    # one spanning-tree basis contained in the cell, then impose the other cell contacts.
    for cell in cells.values():
        E=next(e for e in it.combinations(cell,5)if tree_map(e) is not None)
        U,C=tree_map(E);constraints.extend(C[i]for i in cell)
    if len(echelon(constraints,4))==3:rays.append(r)
R=json.load(open(P/'rays.json'));actual={tuple(x['r']):x for x in R};assert set(rays)==set(actual)
for r in rays:
    a=actual[r];q=lower(r)
    assert {(tuple(v),sum(1<<i for i in c))for v,c in q.items()}==set(zip(map(tuple,a['planes']),a['cells']))
print('PASS independent tree interpolation: 81 bases, 15 hyperplanes, 78 candidate rays, all 30 exact ray planes/contacts')
# Independent fraction-free Gaussian elimination for every subset: not maximal minors.
rr=[tuple(x['r'])for x in R];expected={(tuple(c['S']),tuple(c['w']))for c in json.load(open(P/'circuits.json'))}
found=set()
for m in range(2,6):
    count=0
    for A in it.combinations(range(30),m):
        M=[tuple(rr[j][i]for j in A)for i in range(4)];w=null1(M,m)
        if w and (all(x>0 for x in w)or all(x<0 for x in w)):
            if w[0]<0:w=tuple(-x for x in w)
            assert all(dot(row,w)==0 for row in M);found.add((A,w));count+=1
    print('independent circuit size',m,count)
assert found==expected
print('PASS all 1309 exact positive circuit supports and weights')
