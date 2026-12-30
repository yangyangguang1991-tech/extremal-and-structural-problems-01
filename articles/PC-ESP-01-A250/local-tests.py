"""Recover each Pauli action by direct matrix multiplication. CPython 3.10+."""
from fractions import Fraction as Q
from collections import defaultdict,Counter
from itertools import product
J=(1,1j,-1,-1j)
Z=range(16)
f=tuple(max(0,j.bit_count()-1)for j in Z)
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
from math import factorial
from collections import Counter
def fixed(h,a,t,u,v,c,w,b,e):
    return (0,h,a,t,u,u,v,c,t,a,w,b,v,c,e,e)
def tangent(a,b,c,e):
    return fixed(a,a,a-c,b+e-a-c/2,c,c,b-c,b,e)
def perm(z):
    a,b,c,d=map(int,format(z,'04b'))
    return 8*c+4*b+2*a+(a^b^c^d)
def normalize(row):
    return [(j,k,J.index(v*J[(f[j]-f[k])%4])+(2 if row==10 else 0)) for j,(k,v) in enumerate(ops[row])]
def inv(r):
    p=lambda x:perm(x)if r else x
    return [sorted((p(j),p(k),u%4) for j,k,u in normalize(i)) for i in range(12)]
assert inv(1)==[inv(0)[k]for k in (10,9,11,6,7,8,3,4,5,1,0,2)]
def jet(i,w,k):
    return sum(int(J[(u+k)%4].real)*(w[j]-w[t])**k for j,t,u in normalize(i))*Q(1,2*factorial(k))
from itertools import combinations
wids=[1,2,3,4,5,6,7,8,10,12,14]
def mat(ws,n):
    return [[jet(i,w,1)-jet(0,w,1) for w in ws]for i in range(1,n+1)]
M=mat([[int(i==j)for i in Z]for j in wids],11)
C=mat([fixed(*[int(i==j) for i in range(9)])for j in [0,2,3,4,6]],5)
def determinant(M):
    M=[r[:] for r in M];p=1
    for j in range(len(M)):
        k=next(k for k in range(j,len(M))if M[k][j])
        if k!=j:M[j],M[k]=M[k],M[j];p*=-1
        p*=M[j][j]
        for i in range(j+1,len(M)):
            M[i]=[x-M[i][j]*a/M[j][j]for x,a in zip(M[i],M[j])]
    return p
assert determinant(M)==32 and determinant(C)==-4
print('Full and reduced determinants',determinant(M),determinant(C))
for p in product(range(3),repeat=4):
    if sum(p)>2:continue
    a,b,c,e=map(Q,p);w=tangent(a,b,c,e);d=a-b
    assert all(jet(i,w,1)==-c for i in range(12))
    r=c*(a-c/2);s=-2*d*(d-e)+c*(-2*a+3*b+e)-7*c*c/4;u=c*(2*d+3*c/2)
    assert [jet(i,w,2)+a*a/2 for i in range(6)]==[r,0,0,s,u,0]
    v=fixed(0,0,-s+2*u,-r/2-s/2+u,s-u,0,-2*s+3*u,0,0)
    assert all(jet(i,w,2)+jet(i,v,1)==-a*a/2+2*d*c+3*c*c/2 for i in range(12))
w=tangent(Q(1),Q(5,2),Q(2),-Q(1,2))
assert jet(0,w,3)-jet(1,w,3)==Q(13,4)
def plane(i,a,e):
    return fixed(a,a,a,(0 if i else e),0,0,a-i*e,a-i*e,e)
def series(i,w):
    row=Counter()
    for j,k,u in normalize(i):row[w[j]-w[k]]+=J[u%4]
    return {x:y for x,y in row.items()if y}
for i in (0,1):
    for r in range(12):assert series(r,plane(i,1,9))=={-1:1,1:1}
print('Tangent, correction, cubic obstruction and both planes verified.')
# Rebuild both families directly at each cosine zero. Use a Laurent
# monomial in exp(i*e) and a Gaussian integer, with norm squared 32.
def state(i,t):
    scal=plane(i,t,0);powers=plane(i,0,1)
    v={}
    for j in Z:
        for k,u in cols[j].items():
            c,p=v.get(k,(0,powers[j]))
            assert p==powers[j]
            v[k]=(c+u*J[(f[j]+scal[j])%4],p)
    assert all((c*c.conjugate())==2 for c,p in v.values())
    return v
def purity(v,mask):
    r=Counter()
    for j,k in product(Z,repeat=2):
        m=(j^k)&mask
        a,b=v[j];c,d=v[k];e,h=v[j^m];f,g=v[k^m]
        r[b+d-h-g]+=a*c*(e*f).conjugate()
    return {j:x for j,x in r.items()if x}
def predicted(p):
    ctr=Counter()
    for k,x in enumerate(p):
        for s in product((-1,1),repeat=k):
            ctr[sum(s)]+=Q(64*x,2**k)
    return {j:x for j,x in ctr.items()if x}
for i,t,polys in [(0,1,[[7,6,3],[7,-6,3],[4]]),(1,1,[[8,4,2,0,2],[5,-2,1],[5,-2,1]]),
                  (0,-1,[[6,3,3],[6,-3,3],[6]]),(1,-1,[[6,2,2,0,2],[6,-1,1],[6,-1,1]])]:
    v=state(i,t)
    for m,p in zip([12,10,9],polys):assert purity(v,m)==purity(v,15^m)==predicted(p)
    for m in (1,2,4,8):assert purity(v,m)=={0:512}
print('All purity polynomials verified at both cosine zeros.')
def adjust(r,s,t,l):
    x,y,z=r^s,s^t,t^l
    return J[(x+z-l+2*x*z+(1+2*l)*int(x==y==z==0))%4]
rows=[[adjust(r,s,t,l)for t,l in product([0,1],repeat=2)]for r,s in product([0,1],repeat=2)]
assert len(set(map(tuple,rows)))==3
assert [[rows[i][j]for j in (0,1,3)]for i in (0,1,3)]==[[1j,1,-1j],[1j,-1j,1],[1,1,-1]]
def fourier(cos,sin):
    result=Counter()
    for j,s in cos:result[j]+=s;result[-j]+=s
    for j,s in sin:result[j]-=s*1j;result[-j]+=s*1j
    return {j:s for j,s in result.items()if s}
h,a,t,u,v,c,w,b,e=[11**j for j in range(9)]
D=w-t+v-b+a-c;L=a-t;N=c-v;H=h-a;d=a-b
z=fixed(h,a,t,u,v,c,w,b,e)
assert series(2,z)==fourier([(h,1)],[(b-w,-1),(N,-2)])
assert series(5,z)==fourier([(h,1)],[(b-w,1),(L,-2)])
diff=Counter(series(1,z));diff.subtract(series(5,z))
expected=fourier([(a,1),(a+H,-1)],[(c-u,1),(u-v,1),(c-e,-1),(e-v,-1),(d-N-D,1),(d,-1),(N,1),(L+H,-1),(L,1)])
for sign in (0,1,-1,2,-2):
    rhs=Counter(expected)
    rhs.update({k:v*sign for k,v in fourier([],[(b-w,1),(L,-1),(N,1)]).items()})
    if diff==rhs:break
else:raise ArithmeticError('Unmatched phase identity')
print('Y minus Z residual as a multiple of the sine constraint',sign)
