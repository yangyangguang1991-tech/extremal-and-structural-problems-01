"""Recover each Pauli action by direct matrix multiplication. CPython 3.10+."""
from fractions import Fraction as Q
from collections import defaultdict,Counter
from itertools import product
J=(1,1j,-1,-1j)
Z=range(16)
f=(0,0,0,3,0,0,1,0,0,0,0,2,0,1,3,3)
def output(b):
    for m in (1,2,4):
        if b&m:b^=2*m
    return b
cols=[{output(j&14):1,output(j|1):(-1)**(j&1)} for j in Z]
def pull(b,P):
    mat=[]
    for col in cols:
        d={x^(0 if P=='Z' else b):a*(1j if P=='Y' else 1)*(-1 if P!='X' and x&b else 1) for x,a in col.items()}
        pairs=[(i,sum(v*d.get(u,0) for u,v in c.items())/2)for i,c in enumerate(cols)]
        (edge,)=((i,v)for i,v in pairs if v)
        mat.append(edge)
    m,k=mat[0];n=sum(t for t in (1,2,4,8)if mat[t][1]!=k)
    assert all((j^m,k*(-1)**((j&n).bit_count()))==p for j,p in enumerate(mat))
    return mat,(m,n,J.index(k))
ops,mask=zip(*(pull(b,P)for b in (8,4,2,1)for P in 'XYZ'))
assert list(mask)==[(8,0,0),(9,14,1),(1,14,0),(12,0,0),(13,6,1),(1,6,0),(6,0,0),(7,2,1),(1,2,0),(2,1,0),(3,1,3),(1,0,0)]
def phases(op,h):
    return [v*J[(h[j]-h[k])%4] for j,(k,v) in enumerate(op)]
seq=[phases(op,f) for op in ops]
sig=[int(sum(r).real/6) for r in seq]
assert [sum(r) for r in seq]==[6*s for s in sig] and sig==[1,-1,-1,1,1,1,1,-1,1,1,1,1]
R=[[-s*int(z.imag) for z in r]for s,r in zip(sig,seq)]
take=[1,2,3,4,5,6,7,10,11,12,15]
M=[[Q(row[j]-R[0][j])for j in take]for row in R[1:]]
det=1
for i in range(11):
    u=next(r for r in range(i,11)if M[r][i])
    if u!=i:M[u],M[i]=M[i],M[u];det=-det
    v=M[i][i];det*=v
    for r in range(i+1,11):
        M[r]=[x-a*M[r][i]/v for x,a in zip(M[r],M[i])]
assert det==-224
def poly(op,h,w):
    d=defaultdict(complex)
    for j,v in enumerate(phases(op,h)):
        d[w[j]-w[op[j][0]]]+=v
    return {a:b for a,b in d.items()if b}
def vec(a,b,c,d,e,m):
    return (0,d,a,a,0,d,b,b,c,e,0,d,m,m,d,0)
def plus(*vs):return tuple(map(sum,zip(*vs)))
a,b,c,d,e,m=[9**j for j in range(6)]
def trig(cos,sin):
    z=defaultdict(complex)
    for k,r in cos:z[k]+=r;z[-k]+=r
    for k,r in sin:z[k]-=1j*r;z[-k]+=1j*r
    return {x:y for x,y in z.items() if y}
A=trig([(c,1),(d-e,1),(a,1),(m,1),(b-d,-1)],[(a-d,-1),(d-m,1),(b,-1)])
B=trig([(a,1),(m,1),(b-d,1)],[(e,-1),(d-c,1),(a-d,1),(d-m,-1),(b,-1)])
C=trig([(c-e,1),(d,2)],[])
for op,s,target in zip(ops,sig,[A,B,C,A,B,C,B,A,C,A,B,C]):
    assert {k:s*v for k,v in poly(op,f,vec(a,b,c,d,e,m)).items()}==target
d0=vec(1,0,1,1,0,1)
d1=vec(-1,0,-1,1,2,3)
d2=vec(3,0,-1,1,2,-1)
assert plus(f,f,f,d1,d1)==(0,2,-2,7,0,2,3,0,-2,4,0,8,6,9,11,9)
for w in (d0,d1,d2):
    for op,s in zip(ops,sig):
        tgt={1:3*s,-1:3*s}if w==d0 else {1:2*s,-1:2*s,3:s,-3:s}
        assert poly(op,f,w)==tgt
E=tuple(max(0,j.bit_count()-1)for j in Z)
assert sum(phases(ops[1],E)).real>0
U=plus(E,[int(j>0 and j&4==0) for j in Z])
V=plus(f,[-x for x in d0])
w1=(0,0,0,2,2,0,0,0,2,0,0,0,0,0,0,2)
w2=(0,-2,-2,-2,-2,-2,0,2,0,2,-2,-2,-2,-2,0,-2)
assert all((a-b)%4==0 for a,b in zip(U,plus(V,w1,w2)))
D=[(a-b)//2 for a,b in zip(U,V)]
assert plus(V,D,D)==U
for r,op in enumerate(ops):
    assert not poly(op,V,w1) and not poly(op,plus(V,w1),w2)
    a=-2j if r==6 else 2j
    assert poly(op,V,D)=={-1:a,1:-a}
base=[(x+y)//2 for x,y in zip(U,V)]
# Antipodal signs at midpoints. Gauge at bit string zero is fixed.
cnt=Counter()
for bits in range(1<<15):
    s=bits<<1
    for r,op in enumerate(ops):
        if sum(v*(-1 if (s>>j ^ s>>k)&1 else 1) for j,((k,_),v) in enumerate(zip(op,phases(op,base)))):
            cnt[r]+=1
            break
    else:raise ArithmeticError('Unexpected midpoint')
assert sum(cnt.values())==32768
print('Masks',len(ops),'determinant',det,'directions',3)
print('First failure by Pauli row', [cnt[r] for r in range(12)])
