"""Verify every block by eigenspace nullities over a large prime, plus an exact integer
annihilating polynomial with simple roots that guarantees diagonalizability.
"""
from math import comb, prod
from collections import Counter

def require(b):
    if not b: raise ArithmeticError("Spectral identity failed")
def vectors(d,n):
    if d==1:
        yield (n,)
    else:
        for i in range(n+1):
            for w in vectors(d-1,n-i):
                yield (i,)+w
def kernel(A,e):
    p=1000003
    n=len(A)
    B=[[v-e*(i==j) for j,v in enumerate(r)] for i,r in enumerate(A)]
    pivots={}
    for r in B:
        for i,x in enumerate(r):
            x%=p
            if not x: continue
            if i not in pivots:
                w=pow(x,-1,p)
                pivots[i]=[s*w%p for s in r]
                break
            m=pivots[i]
            for j in range(i,n):r[j]=(r[j]-x*m[j])%p
    return n-len(pivots)

def run():
    blocks=dimensions=0
    for d in range(2,5):
        for m in range(5):
            for k in (1,2,3):
                n=m+2*k
                all_mult=Counter()
                for eta in vectors(d,n):
                    blocks+=1
                    def allowed(j):
                        return [a for a in vectors(d,j) if all(x<=y for x,y in zip(a,eta))]
                    ids=allowed(k)
                    A=[[prod(comb(x-y,z) for x,y,z in zip(eta,a,b)) for b in ids] for a in ids]
                    require(all(sum(row)==comb(m+k,k) for row in A))
                    h=0
                    mult=Counter()
                    for j in range(k+1):
                        size=len(allowed(j))
                        mult[(-1)**j*comb(m+k-j,k-j)]+=size-h
                        h=size
                    require(sum(mult.values())==len(A))
                    I=[[int(i==j) for j in range(h)] for i in range(h)]
                    B=I
                    for e,c in sorted(mult.items()):
                        require(kernel(A,e)==c)
                        dimensions+=1
                        B=[[sum(a*b for a,b in zip(row,col))-e*B[i][j] for j,col in enumerate(zip(*B))] for i,row in enumerate(A)]
                    require(not any(any(row) for row in B))
                    require(sum(r[i] for i,r in enumerate(A))==sum(x*y for x,y in mult.items()))
                    all_mult.update(mult)
                require(sum(all_mult.values())==comb(k+d-1,k)*comb(m+k+d-1,m+k))
    require(blocks==2100)
    print("Blocks",blocks,"nullities including absent layers",dimensions)
if __name__=="__main__":run()
