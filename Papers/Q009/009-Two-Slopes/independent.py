"""Independent two-slope certificate. Python 3.11+, python-flint 0.9.
Build the triangle by summing adjacent entries. Interpolate at 2,...,15.
Verify every proposed rational solution on all columns.
"""
from collections import defaultdict
from functools import cache
from fractions import Fraction as Q
from flint import fmpz_mat, fmpq_mat, nmod_mat
from math import prod, factorial, gcd, lcm

@cache
def terms(d,k=5):
    if k==1: return [(d,)]
    return [(t,)+v for t in range(d+1) for v in terms(d-t,k-1)]
def add(u,v):
    return tuple(a+b for a,b in zip(u,v))
def sub(u,v):
    return tuple(a-b for a,b in zip(u,v))

def top(e,n):
    for j in range(n):
        k=n-1-j
        phase=(n-1+j)%3
        triple=(0,j,k)
        r,s,t=triple[phase:]+triple[:phase]
        left=int(j==0)
        right=int(k==0)
        yield (s-t, s+t-2*r-(1+2*e)*(left+right), (0,1,-1)[phase],
               (-2,1,1)[phase]-2*e*(left+right),left-right)

def moments(e):
    z=Q(-1-3*e,6)
    nodes=range(2,16)
    weights=[prod((z-j)/(k-j) for j in nodes if j!=k) for k in nodes]
    den=lcm(*(v.denominator for v in weights))
    assert 1+3*e+6*z==0
    assert all(sum(k**j*w for k,w in zip(nodes,weights))==z**j for j in range(14))
    table=defaultdict(int)
    for k,w in zip(nodes,weights):
        v=int(w*den)
        row=list(top(e,6*k+3*e))
        while row:
            for cell in row: table[cell]+=v
            row=[add(u,v) for u,v in zip(row,row[1:])]
    grouped=defaultdict(lambda:defaultdict(int))
    for (x,y,a,c,t),v in table.items():
        q=grouped[a,c,t]
        for i in range(12):
            b=v*x**i
            for j in range(12-i):
                q[i,j]+=b
                b*=y
    M=[]
    for d in range(12):
        poly={}
        for h in terms(d):
            i,j,k,l,r=h
            coeff=sum(q[i,j]*a**k*c**l*t**r for (a,c,t),q in grouped.items())
            if coeff:
                assert (i+k+r)%2==0
                poly[h]=Q(coeff,den)*(factorial(d)//prod(map(factorial,h)))
        M.append(poly)
    assert not M[0] and not M[1]
    return M

def large(x):
    x=abs(x)
    assert x
    while (g:=gcd(x,factorial(31)))>1: x//=g
    return x

def matrices(M):
    rules={}
    @cache
    def reduce_term(v):
        for key,rule in rules.items():
            if all(a>=b for a,b in zip(v,key)):
                return reduce_poly({add(sub(v,key),w):c for w,c in rule.items()})
        return {v:1}
    def reduce_poly(p):
        result=defaultdict(int)
        for v,x in p.items():
            for w,y in reduce_term(v).items(): result[w]+=x*y
        return {w:t for w,t in result.items() if t}
    for i,key in [(2,(0,0,0,0,2)),(3,(0,0,0,3,0))]:
        p=reduce_poly(M[i])
        c=p.pop(key)
        assert large(c.numerator)==large(c.denominator)==1
        assert all(3*t+2*b<6 for x,y,a,b,t in p)
        rules[key]={k:-v/c for k,v in p.items()}
        reduce_term.cache_clear()
    def mon(d,sign):
        return [v for v in terms(d) if v[3]<3 and v[4]<2 and (v[0]+v[2]+v[4])%2==sign]
    for sig in (0,1):
        target=(11,0,0,0,0) if sig else (0,11,0,0,0)
        cols=mon(11,sig)
        assert target in cols
        rows=[]
        for i in range(11,3,-1):
            for w in mon(11-i,sig):
                r=reduce_poly({add(k,w):v for k,v in M[i].items()})
                assert set(r)<=set(cols)
                den=lcm(*(q.denominator for q in r.values()))
                assert large(den)==1
                rows.append([int(r.get(c,0)*den) for c in cols])
        yield rows,[int(a==target) for a in cols]

def pivots(A):
    U,r=nmod_mat([[int(y%10007) for y in x] for x in A],10007).rref()
    return [next(j for j in range(U.ncols()) if U[i,j]) for i in range(r)]
def proof(A,b):
    I=pivots(list(zip(*A)))
    V=[A[i] for i in I]
    J=pivots(V)
    assert len(I)==len(J)
    C=fmpz_mat([[row[j] for j in J] for row in V])
    h=fmpz_mat([[b[j] for j in J]])
    y=C.transpose().solve(h.transpose()).transpose()
    assert y*fmpq_mat(fmpz_mat(V))==fmpq_mat(fmpz_mat([b]))
    den=lcm(*(int(c.denominator) for c in y.entries()))
    return len(I),large(den)
def mod_rank(A,p):
    return nmod_mat([[x%p for x in row] for row in A],p).rank()

for e in (0,1):
    M=moments(e)
    for sig,(A,b) in enumerate(matrices(M)):
        print('parity',e,'target',('y','x')[sig],len(A),len(b),flush=True)
        g=0
        for U in (A,A[::-1],A[1::2]+A[::2]):
            r,d=proof(U,b)
            g=gcd(g,d)
            print('selected order',r,'unresolved denominator',g,flush=True)
            if g==1: break
        p=37
        while g!=1 and p<100000:
            if g%p==0:
                v=mod_rank(A,p)
                assert mod_rank(A+[b],p)==v
                print('extra prime',p,'rank',v,flush=True)
                while g%p==0: g//=p
            p+=2
        assert g==1,g
print('All four equations certified over every prime field of characteristic above 31.')
