"""Audit the proposed nodes without executing the node selection algorithm."""
from fractions import Fraction
from math import comb, prod
from pathlib import Path
from functools import lru_cache
import json

@lru_cache(None)
def moments(n):
    return [sum(comb(n,x)*x**d for x in range(n+1)) for d in range(n+1)]

def certify(n,g,k,i):
    assert 1 <= n <= 120 and 0 <= k <= n
    assert len(g)==len(set(g)) and all(0<=a<=n for a in g)
    assert 1<=len(i)<=k+1 and len(set(i))==len(i) and set(i)<=set(g)
    p=[1]
    for root in i:
        p=[a-root*b for a,b in zip([0]+p,p+[0])]
    m=moments(n)
    def integrate(poly,e):
        return sum(m[e+j]*a for j,a in enumerate(poly))
    mass=Fraction(0)
    for t in i:
        coeff=[]
        carry=0
        for a in p[:0:-1]:
            carry=carry*t+a
            coeff.append(carry)
        assert carry*t+p[0]==0
        w=Fraction(integrate(coeff[::-1],0), (1<<n)*prod(t-b for b in i if t!=b))
        assert w>=0
        mass+=w
    assert mass==1
    for e in range(k+1-len(i)):
        assert integrate(p,e)==0
    if k<n:
        e=k+1-len(i)
        delta=integrate(p,e)
        assert delta and all(delta*y**e*prod(y-b for b in i)<=0 for y in g)
    return k

def endpoint(n,k,shifted):
    if k%2==0:
        n-=1
        k-=1
    def valid(a):
        low,high=1,n-2*a
        for j in range(1,(k-1)//2+1):
            if high<=0:
                return False
            off=j*(n+1-j)
            if shifted:
                v=n+2-2*j
                off=Fraction(j*(n+2-j)*v*v,v*v-1)
            low,high=high,(n-2*a)*high-off*low
        return high>=0
    return max(a for a in range(n//2+1) if valid(a))

def run():
    records=iter(json.loads(Path(__file__).with_name("nodes.json").read_bytes()))
    def query(n,expected):
        size,y,k,chosen=next(records)
        assert size==n and sorted(y)==list(expected)
        return certify(n,y,k,chosen)
    hits=[0,0]
    R={}
    total=0
    for n in range(1,65):
        S=[0]*(n+1)
        for k in range(1,n+1):
            R[n,k]=0
        for a in range(1,n//2+1):
            r=query(n,range(a,n+1))
            s=query(n,range(a,n-a+1))
            for k in range(1,r+1):
                R[n,k]=a
            for k in range(1,s+1):
                S[k]=a
            total+=2
        for k in range(1,n+1):
            x=R[n,k]
            if k%2==0:
                assert x==R[n-1,k-1] and S[k]==(0 if k==n else R[n,k+1])
            else:
                assert x==S[k]
            lo=endpoint(n,k,True)
            hi=endpoint(n,k,False)
            assert lo<=x<=hi<=lo+1
            if hi>lo:
                hits[x-lo]+=1
    assert total==2048 and len(R)==2080 and hits==[214,317]
    residues=[]
    for n,m in [(30,3),(60,3),(90,3),(120,3),(120,4),(120,5)]:
        one=[]
        avoid=[]
        for r in range(m):
            one.append(query(n,[x for x in range(n+1) if x%m==r]))
            avoid.append(query(n,[x for x in range(n+1) if x%m!=r]))
        residues.append([n,m,one,avoid])
    assert next(records,None) is None
    assert sum(comb(9,x)*prod(x-t for t in (2,4,5,7,8)) for x in range(10))==-1792
    print(json.dumps(dict(intervals=total,parameters=len(R),lower=hits[0],upper=hits[1],residues=residues),sort_keys=True))

if __name__=="__main__":
    run()
