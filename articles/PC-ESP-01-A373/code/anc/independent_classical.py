from fractions import Fraction as F
from itertools import product
from collections import deque
# independent direct literal rows from the theorem, no imports from research code.
rows=[
 [(0,-1,-1,0,0),(0,1,0,0,-1),(0,0,0,0,0),(0,0,1,0,-1),(-1,1,1,0,1)],
 [(0,-1,-2,-1,0),(0,1,0,0,-1),(0,0,1,-1,0),(0,-1,1,1,-1),(-1,1,1,1,1)],
 [(0,-1,-2,0,0),(0,1,0,-1,-1),(0,0,1,-1,0),(0,0,1,0,-1),(-1,1,1,1,1)],
 [(-1,-1,-1,1,1),(0,1,0,-1,0),(0,1,0,0,-1),(0,0,1,-1,0),(0,0,1,0,-1)]]
def det(a,b,bs):
    v=(1,int(a==1),int(a==2),int(b==1),int(b==2))
    return [v]+[tuple(x*y for x in v) for y in bs]
def score(k,ds):
    drop=4 if k==3 else 0
    z=[ds[0]]+[ds[i+1] for i in range(5) if i!=drop]
    return sum(x*y for row,v in zip(rows[k],z) for x,y in zip(row,v))
def trans(a,b,bs,s,i,j):
    if s:a,b=b,a;bs=(1-bs[0],1-bs[2],1-bs[1],1-bs[3],bs[4])
    if i:a=3-a if a else 0;bs=(bs[2],bs[3],bs[0],bs[1],bs[4])
    if j:b=3-b if b else 0;bs=(bs[1],bs[0],bs[3],bs[2],bs[4])
    return a,b,bs
for k in range(4):
    vals=[score(k,det(a,b,bs)) for a,b in product(range(3),repeat=2) for bs in product((0,1),repeat=5)]
    assert max(vals)==0
for a,b in product(range(3),repeat=2):
    for bs in product((0,1),repeat=5):
        p=F((a!=0)+(b!=0),4);d=F(bs[4]);x=p*d
        ell=F(sum((a==i)*(1-bs[2*(i-1)+j-1])+(b==j)*bs[2*(i-1)+j-1] for i,j in product((1,2),repeat=2)),4)
        r=F(sum((a==3-i)*bs[2*(i-1)+j-1]+(b==3-j)*(1-bs[2*(i-1)+j-1]) for i,j in product((1,2),repeat=2)),8)
        fs=[2*ell+d-3*x,3*ell+2*r+d-4*x,p+3*ell-r+d-4*x,1-4*p+4*ell]
        for k in range(4):
            val=-F(sum(score(k,det(*trans(a,b,bs,*s))) for s in product((0,1),repeat=3)),8)
            assert val==fs[k],(a,b,bs,k,val,fs[k])
print("four classical row bounds + 288 × 4 independent exact orbit coefficient identities PASS")
# Integer max-flow for each deletion, independent of the research recursion.
def flow(M,A,B):
    G=[[0]*8 for _ in range(8)]
    for i in range(3):G[0][i+1]=A[i];G[i+4][7]=B[i]
    for i,j in product(range(3),repeat=2):G[i+1][j+4]=M[i][j]
    n=0
    while True:
        Q=deque([0]);par={0:-1}
        while Q and 7 not in par:
            x=Q.popleft()
            for y,c in enumerate(G[x]):
                if c and y not in par:par[y]=x;Q.append(y)
        if 7 not in par:break
        w=7;delta=10**9
        while w:delta=min(delta,G[par[w]][w]);w=par[w]
        w=7
        while w:G[par[w]][w]-=delta;G[w][par[w]]+=delta;w=par[w]
        n+=delta
    if n!=sum(A):return None
    Y=[[G[j+4][i+1] for j in range(3)] for i in range(3)]
    assert list(map(sum,Y))==A and list(map(sum,zip(*Y)))==B
    assert all(0<=Y[i][j]<=M[i][j] for i,j in product(range(3),repeat=2))
    return Y
for j,N in [(F(1,8),16),(F(1,6),24)]:
    pp,ell,r,d,x=[F(3,4)-3*j,F(1,2)-3*j,F(1,4)-j,2-9*j,1-5*j]
    m=[1-2*pp,pp,pp]; obs=[]
    for i,k in product((1,2),repeat=2):
        A=[F(1,2)-pp+ell/2-r,F(0),F(0)];A[i],A[3-i]=pp-ell/2,r
        B=[F(1,2)-pp-ell/2+r,F(0),F(0)];B[k],B[3-k]=ell/2,pp-r
        obs.append((A,B))
    obs.append(([d-2*x,x,x],[d-2*x,x,x]))
    def ints(a):
        assert all((N*v).denominator==1 for v in a)
        return [int(N*v) for v in a]
    m=ints(m); obs=[(ints(A),ints(B)) for A,B in obs]
    for drop in range(5):
        found=False
        for a,b,c,d0 in product(range(m[1]+1),repeat=4):
            M=[[m[0]-2*m[1]+a+b+c+d0,m[1]-a-c,m[2]-b-d0],[m[1]-a-b,a,b],[m[2]-c-d0,c,d0]]
            if min(map(min,M))<0:continue
            if all(flow(M,A,B) is not None for k,(A,B) in enumerate(obs) if k!=drop):
                assert list(map(sum,M))==m and list(map(sum,zip(*M)))==m
                found=True;break
        assert found,(j,drop)
        print('independent max-flow witness',str(j),'drop',drop,M)
print('all ten endpoint deletion-local couplings PASS')
