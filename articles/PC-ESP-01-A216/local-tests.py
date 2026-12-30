"""Direct nodal evaluation and exact division-free determinant signs."""
from math import comb,prod
from fractions import Fraction as Q
from pathlib import Path
import json
def need(v):
    if not v:raise ValueError('failed integer comparison')
rows=json.loads((Path(__file__).parent/'code'/'nodes.json').read_bytes())
index={}
for n,g,k,I in rows:
    key=(n,tuple(g))
    need(1<=len(I)<=k+1<=n+1 and len(set(I))==len(I) and set(I)<=set(g))
    w=[comb(n,x)for x in range(n+1)]
    vals=[prod(x-y for y in I)for x in range(n+1)]
    nonzero=[(x,p*w[x])for x,p in enumerate(vals) if p]
    masses={}
    for t in I:
        base=prod(t-y for y in I if t!=y)
        value=w[t]*base+sum(v//(x-t) for x,v in nonzero)
        need(value*base>=0)
        masses[t]=Q(value,base)
    for j in range(k+1):
        # Check the binomial basis directly at the nodes.
        need(sum(m*comb(t,j) for t,m in masses.items())==comb(n,j)*(1<<(n-j)))
    if k<n:
        e=k+1-len(I)
        sep=sum(v*x**e for x,v in nonzero)
        need(sep and all(sep*vals[t]*t**e<=0 for t in g))
    need(index.get(key,k)==k)
    index[key]=k
def spectrum(n,k,shift):
    if k%2==0:return spectrum(n-1,k-1,shift)
    off=[]
    for j in range(1,(k+1)//2):
        v=n+2-2*j
        off.append((j*(n+2-j)*v*v,v*v-1) if shift else (j*(n+1-j),1))
    def psd(a):
        x=n-2*a
        prev,cur,last=1,x,1
        for u,v in off:
            if cur<=0:return False
            prev,cur,last=cur,v*x*cur-u*last*prev,v
        return cur>=0
    lo,hi=-1,n//2+1
    while hi-lo>1:
        t=(lo+hi)//2
        if psd(t):lo=t
        else:hi=t
    return lo
R={}
hits=[0,0]
num=0
for n in range(1,65):
    S={}
    for k in range(1,n+1):
        def feasible(both):
            return max([0]+[a for a in range(1,n//2+1) if index[n,tuple(range(a,1+n-a*both))]>=k])
        x=R[n,k]=feasible(0)
        S[k]=feasible(1)
        l,u=spectrum(n,k,1),spectrum(n,k,0)
        need(l<=x<=u<=l+1)
        if u>l:hits[x-l]+=1
    num+=2*(n//2)
    for k in S:
        if k%2:need(R[n,k]==S[k])
        else:need(R[n,k]==R[n-1,k-1] and S[k]==(0 if k==n else R[n,k+1]))
need(hits==[214,317] and num==2048 and len(R)==2080)
print("Intervals",num,"pairs",len(R),"endpoint counts",hits)
extra=0
for n,m,one,two in [(30,3,[11,9,9],[17,15,15]),(60,3,[19,17,17],[31]*3),
        (90,3,[27,25,25],[47]*3),(120,3,[35,34,34],[61,62,62]),
        (120,4,[23,21,21,21],[119]*4),(120,5,[15,13,13,13,13],[83,83,84,84,83])]:
    for yes,tab in [(True,one),(False,two)]:
        for i,k in enumerate(tab):
            need(index[n,tuple(x for x in range(n+1)if (x%m==i)==yes)]==k)
            extra+=1
need(num+extra==len(rows)==2090)
print('Residue checks',extra,'total rows',len(rows))
q=lambda t:prod(t-i for i in (2,4,5,7,8))
need(sum(comb(9,x)*q(x)for x in range(10))==-1792 and min(map(q,range(2,10)))==0)
