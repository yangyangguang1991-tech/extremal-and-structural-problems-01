"""Independent full-column tests for the finite character and interval matrices.
Use Python 3.12, python-flint 0.9.0, and the indicated CSV table.
The table supplies parameter choices. No rank is accepted from the table.
"""
from math import gcd,lcm,prod,isqrt
from pathlib import Path
from itertools import product
from functools import lru_cache
from fractions import Fraction
from collections import defaultdict
import csv,sys,os,json,math
from concurrent.futures import ProcessPoolExecutor

@lru_cache(None)
def factors(n):
    xs=[]
    d=2
    while d*d<=n:
        if not n%d:
            u=1
            while not n%d:u*=d;n//=d
            xs.append((d,u))
        d+=1
    if n>1:xs.append((n,n))
    return xs

def phi(n):return prod(u-u//p for p,u in factors(n))
def prime(n):return n>=2 and factors(n)==[(n,n)]
def insist(v):
    if not v:raise ValueError("invalid parameter or deficient rank")
def exactorder(x,n,p):
    return pow(x,n,p)==1 and all(pow(x,n//l,p)!=1 for l,_ in factors(n))

def cyclic_fourier(A,a,p):
    # (i+j choose 2) - (i choose 2) - (j choose 2) = ij
    from flint import nmod_poly
    n=len(A)
    if n<12:return [sum(x*pow(a,i*j,p) for j,x in enumerate(A))%p for i in range(n)]
    w=[pow(a,i*(i-1)//2,p) for i in range(2*n-1)]
    iw=[pow(z,-1,p) for z in w[:n]]
    poly=nmod_poly(w,p)*nmod_poly([x*y%p for x,y in zip(A,iw)][::-1],p)
    return [int(poly[n-1+i])*iw[i]%p for i in range(n)]
def columns161(row):
    from flint import nmod_mat
    q,L,g,N,b,B,p,root,reported,depth,trials=row
    n=phi(q)
    orders=[];divs=factors(q)
    for l,u in divs:
        if l>2:orders.append(phi(u))
        elif u>2:
            orders.append(2)
            if u>4:orders.append(u//4)
    insist(N==n//2==reported and L==lcm(*orders) and g==gcd(q,L))
    if phi(g)<=2:
        insist((b,B,p,root,depth,trials)==(1,N,0,0,0,0))
        return 0,N,0,0,0
    m=lcm(q,L)
    insist(B*b==N and 2*b==phi(g) and prime(p) and exactorder(root,m,p))
    # Use a different generator and the reverse order of the local coordinates.
    cyclic=[]
    for l,u in reversed(divs):
        if l>2:
            v=next(x for x in range(2,u) if exactorder(x,phi(u),u))
            local=[(pow(v,-1,u),phi(u))]
        else:local=([(pow(5,-1,u),u//4)] if u>4 else [])+([(u-1,2)] if u>2 else [])
        for v,d in local:
            t=(1+(v-1)*(q//u)*pow(q//u,-1,u))%q
            insist(exactorder(t,d,q))
            cyclic.append((t,d))
    bases,orders=zip(*cyclic)
    X=list(product(*(range(d) for d in orders)))
    elements=[prod(pow(t,v,q) for t,v in zip(bases,x))%q for x in X]
    insist(len(set(elements))==n==len(X))
    table=dict(zip(elements,X))
    def dot(x,y):return sum((L//d)*i*j for i,j,d in zip(x,y,orders))%L
    units=[e for e in elements if e%g==1]
    # Explicitly restrict to generators of the kernel, computed by local orders.
    ker=[]
    for t,d in cyclic:
        k=next(v for v in range(1,d+1) if pow(t,v,g)==1)
        ker.append(k)
    insist(prod(d//v for d,v in zip(orders,ker))==len(units)==n//phi(g))
    blocks=defaultdict(list)
    for x in X:
        if dot(x,table[q-1]):
            blocks[tuple(k*i%d for i,k,d in zip(x,ker,orders))].append(x)
    insist(len(blocks)==B and all(len(a)==b for a in blocks.values()))
    z=pow(root,m//q,p); w=pow(root,m//L,p)
    U=[pow(z,u,p) for u in elements]
    F=[(u+1)*pow(u-1,-1,p)%p for u in U]
    step=1
    for d in reversed(orders):
        for start in range(0,n,d*step):
            for off in range(start,start+step):
                F[off:off+step*d:step]=cyclic_fourier(F[off:off+step*d:step],pow(w,L//d,p),p)
        step*=d
    values=dict(zip(X,F))
    for x in (X[1],X[-1]):
        direct=sum((y+1)*pow(y-1,-1,p)*pow(w,dot(x,v),p) for v,y in zip(X,U))%p
        insist(values[x]==direct)
    # Alternate lift of each row. Use batch rank over the prime field, not a row counter.
    lifts=[]
    for t in range(1,L):
        if gcd(t,L)==1:
            u=next(s for s in range(m-L+t,0,-L) if gcd(s,q)==1)
            lifts.append((t,table[u%q]))
            if len(lifts)==depth:break
    insist(len(lifts)==depth and depth>=b)
    for block in blocks.values():
        mat=[]
        for t,v in lifts:
            cols=[tuple(a*t%d for a,d in zip(x,orders)) for x in block]
            mat.append([values[y]*pow(w,-dot(y,v),p)%p for y in cols])
        insist(nmod_mat(mat,p).rank()==b)
    return 1,N,B,p,b

def columns162(row):
    from flint import nmod_mat
    p,q,kind,L,z,N,s,trials=row
    insist(prime(p) and p*p==q and prime(L) and exactorder(z,p,L))
    insist(N==(p-1)//2 and s>=N)
    powers=[pow(z,i,L) for i in range(p)]
    geom=[0]+[pow(t-1,-1,L) for t in powers[1:]]
    cols=[]
    for a in range(1,N+1):
        t=(pow(a,p-1,p*p)-1)//p
        u=pow(-a,-1,p)
        cols.append([powers[t*r%p]*geom[u*r%p]%L for r in range(1,s+1)])
    insist(nmod_mat(cols,L).rank()==N)
    return N

def columns163(row):
    p,q,N,limit,rank=row
    insist(prime(p) and q==p*p and N==rank==(p+1)//2 and N<=limit<=p)
    # Each interval is built using a congruence predicate on its row index.
    mask=(1<<limit)-1
    pivots={limit-1:mask}
    for a in range(1,N):
        h=(pow(a,p-1,q)-1)//p
        bits=bytearray((limit+7)//8)
        v=(-h*a)%p
        for j in range(limit):
            if 0<v<=a:bits[j//8]|=1<<(j%8)
            v+=a
            if v>=p:v-=p
        x=int.from_bytes(bits,'little')
        while x:
            k=x.bit_length()-1
            if k not in pivots:
                pivots[k]=x
                break
            x^=pivots[k]
        insist(x)
    insist(len(pivots)==N)
    return N

if __name__=="__main__":
    path=Path(sys.argv[1])
    key=path.name[:3]
    with path.open(encoding="utf-8-sig") as f:
        it=csv.reader(f);next(it)
        rows=[tuple(map(int,r)) for r in it]
    limit={"161":8192,"162":1000,"163":5000}[key]
    insist([r[0] for r in rows]==[j for j in range(3,limit+1) if key=="161" or prime(j)])
    if len(sys.argv)>3:rows=rows[int(sys.argv[3])::int(sys.argv[4])]
    with ProcessPoolExecutor(max_workers=int(sys.argv[2]) if len(sys.argv)>2 else 2) as ex:
        output=list(ex.map(globals()["columns"+key],rows,chunksize=8))
    if key=="161":
        print('Total, modular, columns, modular columns, blocks, largest prime, largest block')
        print(len(rows),sum(x[0] for x in output),sum(x[1] for x in output),sum(x[0]*x[1] for x in output),sum(x[2] for x in output),max(x[3] for x in output),max(x[4] for x in output))
    else:print('Prime count and total rank',len(rows),sum(output))
