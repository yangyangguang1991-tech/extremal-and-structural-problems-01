"""A finite-difference proof of sufficient cutoffs for equally spaced Dicke weights."""
from math import prod
from functools import lru_cache

def det(a):
    """Fraction-free elimination with row swaps and checked divisions."""
    b=[row[:] for row in a]
    n=len(b)
    sign=den=1
    for j in range(n-1):
        pivot=next((i for i in range(j,n) if b[i][j]), None)
        if pivot is None:return 0
        if j!=pivot:
            b[j],b[pivot]=b[pivot],b[j]
            sign=-sign
        for i in range(j+1,n):
            for h in range(j+1,n):
                b[i][h],extra=divmod(b[j][j]*b[i][h]-b[i][j]*b[j][h],den)
                if extra:raise ArithmeticError("nonexact division")
        den=b[j][j]
    return sign*b[-1][-1]

def mul(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):out[i+j]+=a*b
    return out

def falling(x,a):
    return prod(range(x-a+1,x+1))

def cutoff(k):
    r=k//2
    b=r+1
    polynomial=[0,1] if k%2 else [1]
    for i in range(1,b):
        for twice in range(2):polynomial=mul(polynomial,[-i,b])
    # At degree k-1 use the two Markov-Lukacs blocks.
    blocks=[([0,1],r),([1,-1],r)] if k%2==0 else [([1],r+1),([0,1,-1],r)]
    caps=[k]+[k*j for _,size in blocks for j in range(1,size+1)]
    @lru_cache(None)
    def values(t,e):
        n=b*t+e
        w=[n*i//b for i in range(1,b)]
        if k%2:w.append(0)
        if n<=k or any(abs(x-y)<=k for i,x in enumerate(w) for y in w[:i]):
            raise ValueError("separation")
        u=[sum(falling(x,a) for x in w)*falling(n-a,k-a) for a in range(k+1)]
        g=[-sum(p*x for p,x in zip(polynomial,u,strict=True))]
        for h,size in blocks:
            v=[sum(c*u[j+i] for i,c in enumerate(h)) for j in range(2*size-1)]
            for j in range(1,size+1):
                g.append(det([v[a:a+j] for a in range(j)]))
        return g
    def works(t,e):
        vals=[values(t+h,e) for h in range(max(caps)+1)]
        for j,d in enumerate(caps):
            col=[v[j] for v in vals[:d+1]]
            if col[0]<=0:return False
            while len(col)>1:
                col=[y-x for x,y in zip(col,col[1:])]
                if col[0]<0:return False
        return True
    results=[]
    for e in range(b):
        start=k+1
        while not works(start,e):start*=2
        lower=k
        while lower+1<start:
            mid=(lower+start)//2
            if works(mid,e):start=mid
            else:lower=mid
        results.append(start)
    # Last potentially unproved integer in each residue class is b*(t-1)+e.
    return 1+max(b*(t-1)+e for e,t in enumerate(results)),results

if __name__=="__main__":
    for k in range(2,13):
        n,starts=cutoff(k)
        print("survivors",k,"sufficient N",n,"starts",*starts,flush=True)
