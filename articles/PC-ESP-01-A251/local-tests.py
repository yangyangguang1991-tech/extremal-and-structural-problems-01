"""Use literal input coefficients only. Exact complex Schur complements."""
import ast
from pathlib import Path
from math import comb
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations
def rotate(x,n):
    return ((x<<1)&((1<<n)-1))+(x>>(n-1))
def orbit(x,n):
    r={x}
    for _ in range(n-1):
        x=rotate(x,n);r.add(x)
    return r
def orbs(n,top=False):
    ids={};reps=[]
    for x in range(1<<n):
        if x in ids or x.bit_count()>n//2 or (top and x.bit_count()!=n//2):continue
        for a in orbit(x,n):ids[a]=len(reps)
        reps.append(x)
    return reps,ids
def edges(n):
    # Use the highest site, then reduce each endpoint to an orbit.
    reps,ids=orbs(n)
    b=1<<(n-1)
    return [(i,ids[x|b] if (x|b) in ids else ids[x^(b-1)],(x|b) not in ids)for x,i in ids.items() if not x&b]
def positive(M):
    # Reverse order. Each elimination is in the Gaussian integers.
    prev=1
    for k in reversed(range(len(M))):
        p,z=M[k][k];assert p>0 and not z
        for i in range(k):
            a,b=M[i][k]
            for j in range(i,k):
                c,d=M[j][k];x,y=M[i][j]
                u,r=divmod(p*x-a*c-b*d,prev)
                v,s=divmod(p*y+a*d-b*c,prev)
                assert r==s==0
                M[i][j]=(u,v)
        prev=p
def add(M,i,j,a,b=0):
    if i>j:i,j,b=j,i,-b
    x,y=M[i][j];M[i][j]=(x+a,y+b)
def separate(fn,full):
    rows=ast.literal_eval(next(x.value for x in ast.parse(Path('code',fn).read_text('utf8')).body if isinstance(x,ast.Assign) and x.targets[0].id=='WEIGHTS'))
    ed=edges(7)
    assert len(ed)==42 and sum(t for _,_,t in ed)==20
    passed=0;left=Counter()
    for bits in range(512):
        sig=[1]+[1-2*(bits>>i&1) for i in range(9)]
        opp=sum(sig[i]!=sig[j] and not t for i,j,t in ed)
        if opp<10 or opp>12:continue
        if bits not in rows:left[opp]+=1;continue
        g=rows[bits];d=g[:9];b=g[9:]
        if not full:assert b[-2:]==[0,0]
        M=[[(0,0)]*10 for _ in range(10)]
        for i,x in enumerate(d+[-sum(d)]):add(M,i,i,2*(x-b[0]-b[3]))
        for i,j,t in ed:
            k=4 if t else 2*int(sig[i]==sig[j]);m=sig[j]if t else 1
            if i==j:add(M,i,i,2*m*b[k])
            else:add(M,i,j,m*b[k],-m*b[k+1])
        positive(M);passed+=1
    assert len(rows)==passed==(216 if full else 150) and passed+sum(left.values())==216
    assert set(left)<={10,12}
    print('Seven sites, positive forms',passed,'remaining by opposite-sign count',sorted(left.items()))
def solve(J,F):
    n=len(J)
    A=[list(row)+[Q(i==j)for j in range(n)]+[F[i]]for i,row in enumerate(J)]
    for i in range(n):
        j=max(range(i,n),key=lambda j:abs(A[j][i]))
        A[i],A[j]=A[j],A[i]
        A[i]=[Q(x)/A[i][i] for x in A[i]]
        for j in range(n):
            if i!=j:A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    assert max(sum(map(abs,r[n:-1]))for r in A)<100
    return max(abs(r[-1])for r in A)
def literal(text,v):
    return ast.literal_eval(text.split('const '+v+'=')[1].split(';')[0].replace('n',''))
from itertools import permutations
separate('cyclic-light.py',False)
s=Path('code/150E-verify.cjs').read_text('utf8')
data=literal(s,'certificates')
graphs=[{12,23,34,45,15},{12,23,13,45}]
def edge(a,b):return min(a,b)*10+max(a,b)
def rep(edges,ss):
    reps=[]
    for perm in permutations(range(1,6)):
        g={edge(perm[e//10-1],perm[e%10-1])for e in edges}
        if g in graphs:
            reps.append((graphs.index(g),sum(1<<(perm[j]-1)for j in range(5) if ss>>j&1)))
    return min(reps)
all_pairs=[10*a+b for a,b in combinations(range(1,6),2)]
needed=set()
for ix in range(1024):
    g={x for j,x in enumerate(all_pairs)if ix>>j&1}
    ds=[sum(i in divmod(x,10) for x in g)for i in range(1,6)]
    if not set(ds)<={1,2}:continue
    p=lambda i,j:2*int(edge(i,j) in g)-1
    signs=set()
    for i,d in enumerate(ds,1):
        a,b,c,r=[k for k in range(1,6)if k!=i]
        q=p(a,b)*p(c,r)+p(a,c)*p(b,r)+p(a,r)*p(b,c)
        signs.add(-(2*d-3)*(1 if q>0 else -1))
    if len(signs)==1:
        assert signs=={-1}
        for ss in range(32):
            if ss.bit_count()%2:needed.add(rep(g,ss))
assert len(needed)==len(data)==10
assert {rep(graphs[i],ss) for i,ss,row in data}==needed
sums=[]
for g,ss,row in data:
    L=row[16:];L.append(10**9-sum(L))
    M=[[(0,0)]*32 for _ in range(32)]
    sign={}
    for j,a in enumerate(x for x in range(32) if x.bit_count()<=2):
        z=1-2*((ss&a).bit_count()%2)
        if a.bit_count()==2:
            i,r=[j+1 for j in range(5) if a>>j&1]
            z*=1 if edge(i,r) in graphs[g] else -1
        for b in (a,a^31):
            sign[b]=z
            add(M,b,b,row[j]-sum((-1)**(b>>i&1)*L[3*i+2] for i in range(5)))
    for a in range(32):
        for i in range(5):
            b=a^(1<<i)
            if a<b:
                if sign[a]==sign[b]:add(M,a,b,0,L[3*i+1])
                else:add(M,a,b,-L[3*i])
    positive(M)
    sums.append((sum(row[:16]),g,ss))
assert max(sums)==(5769294493,0,31)
print('Upper forms',len(needed),'maximum diagonal sum',max(sums)[0])
# Differentiate the trigonometric expressions as sums of harmonics.
roots=literal(s,'seeds')
rts=[(Q(x*x-y*y,x*x+y*y),Q(2*x*y,x*x+y*y)) for x,y in roots]+[(0,1)]
def trig(k,*ii):
    a,b=Q(1),Q(0)
    dx=[0]*8
    for j in ii:
        c,d=rts[abs(j)-1];u=-1 if j<0 else 1
        a,b=a*c-u*b*d,b*c+u*a*d
        dx[abs(j)-1]+=u
    return [(a,b)[k]]+[(-b,a)[k]*v for v in dx[:7]]
# Harmonic products evaluated by the angle addition formulas.
def one(k,ii):return trig(k,*ii)
def pair(k,x,j,y):
    plus=one(k^j,x+y);minus=one(k^j,x+[-a for a in y])
    return [(a*(-1 if j*k else 1)+b*(-1 if j and not k else 1))/2 for a,b in zip(plus,minus)]
def weighted(*kw):return [sum(a*u[i] for a,u in kw)for i in range(8)]
def long(k):
    return weighted(*[(t,one(k,[j,j]))for j,t in enumerate((1,3,1,1),4)])
Z=long(0)
assert Q(4630835575320627,10**15)<Z[0]<Q(4630835575320628,10**15)
eqs=[weighted((2,long(1)))]
for i in range(3):
    v=[8]*i
    X=weighted((1,pair(0,[1],0,[4,-5])),(2,pair(0,[2],0,[5,6]+v)),(2,pair(0,[3],0,[5,-7])),(-1,pair(1,[3,-2],1,[6,7]+v)))
    Y=weighted((1,pair(1,[1],0,[4,5]+v)),(2,pair(1,[2],0,[5,-6])),(2,pair(1,[3],0,[5,7]+v)),(-1,one(1,[6,6]+v)),(1,one(1,[7,7]+v)),(1,pair(0,[3,-2],1,[7,-6])))
    for L in [X,Y]:eqs.append(weighted((2,L),(i-1,Z)))
assert solve([u[1:]for u in eqs],[u[0]for u in eqs])<Q(9,10**15)
print('Newton correction, inverse and initial Z verified.')
