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
separate('cyclic-center.py',True)
for k in (3,5,6):
    n=2*k+1;reps,ids=orbs(n,True)
    arcs=Counter((i,ids[x^((1<<(n-1))-1)]) for x,i in ids.items() if x<(1<<(n-1)))
    assert all(arcs[j,i]==x for (i,j),x in arcs.items())
    if k==3:
        assert [sorted(reps[j]for j in range(5)for r in range(arcs[i,j]))for i in range(5)]==[[7,7,11,13],[7,13,19,21],[7,11,19,21],[11,13,19,19],[11,13,21,21]]
        continue
    colors=[]
    for i in range(len(reps)):
        score=sum(arcs[i,j]*(1-2*c) for j,c in enumerate(colors))
        colors.append(int(score>0))
    count=sum(w for (i,j),w in arcs.items() if colors[i]!=colors[j])
    obs=(len(colors),sum(colors),count,sum(arcs.values()))
    assert obs==((42,17,164,252) if k==5 else (132,68,628,924))
    print('Directed cut',obs)
for k in range(5,24):
    m=comb(2*k,k)
    a,b,c,d,e=[Q(comb(2*k,k-i),m) for i in range(1,6)]
    assert b-d<=Q(1,2)<=b+d and c-e<=Q(1,2)
    assert a*a<=2*(c+Q(1,2))**2
    A=m//(k+1)
    t2=Q(4,25) if k<=6 else Q(A-6*k,(2*k+3)*A-6*k)
    assert a*a*t2>=max(0,Q(1,2)-c-e)**2
assert c+e>Q(1,2)
data=literal(Path('code/150C-verify.cjs').read_text('utf8'),'data')
u=[(Q(x*x-y*y,x*x+y*y),Q(2*x*y,x*x+y*y),s)for x,y,s in data]
cols=[9,15,1,23,8,14]
F=[-35,0,0,-35,0,0]
J=[[0]*6 for _ in F]
for i,j,t in edges(9):
    x,y,s=u[i];a,b,r=u[j]
    p=4 if t else 2*int(s==r)
    h=r if t else 1
    v,w=h*(x*a+y*b),h*(x*b-y*a)
    F[p]+=v;F[p+1]+=w
    for l,k in enumerate(cols):
        z=int(k==j)-int(k==i)
        J[p][l]-=z*w;J[p+1][l]+=z*v
assert max(map(abs,F))<Q(1,10**9)
assert solve(J,F)<Q(1,10**7)
print('Nine-site residual, inverse row norm and correction verified.')
