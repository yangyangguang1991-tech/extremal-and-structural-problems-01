"""Check by deleting the low bits. Python 3.10+, standard library."""
from collections import Counter
from itertools import product, combinations_with_replacement
from functools import lru_cache
from math import prod
from pathlib import Path

def require(t):
    if not t:raise ValueError('certificate rejected')

# Each field has eleven bits. The vector at the next level uses at most ten.
def pack(t):return sum(x<<(11*i) for i,x in enumerate(t))
I=pack((1,)*8)
W=I<<10
pat=[pack(tuple(1-((j & a).bit_count()&1) for j in (1,2,4,7,8,11,13,14))) for a in range(16)]
require(len(set(pat))==16)

@lru_cache(None)
def increments(odd):
    return tuple(Counter(t & odd for t in pat).items())

@lru_cache(120000)
def count(u):
    # u is a vector of thresholds no larger than 512 except on the first call.
    if u==I:return 1
    if not (u&W) and (((u|W)-I)&W)!=W:return 0
    down=(u-(u&I))>>1
    return sum(num*count(down+add) for add,num in increments(u&I))

def size(v):
    require(len(v)==8 and min(v)>=1 and max(v)<=1024)
    return count(pack(v))

def verify(tree,mode):
    tokens=tree.read_text('ascii').splitlines()
    require(len(tokens)==12)
    tally=Counter()
    steps=Counter()
    mx=0
    minA=1024
    maxZ=0
    for u,src in enumerate(tokens):
        C=512>>(u//4)
        B=C>>(u%4)
        stack=[([B,B,C,512],[2*B,2*B,2*C,1024],0)]
        for w in src.split():
            aa,bb,level=stack.pop()
            mx=max(mx,level)
            lo=[max(aa[:j]) for j in range(1,5)]
            hi=[min(bb[j:]) for j in range(4)]
            require(all(a<=b for a,b in zip(lo,hi)))
            if w in ('0','1','2','3'):
                i=int(w)
                a,b=lo[i],hi[i]
                z=(a+b)//2
                require(a<z<b)
                lower=lo.copy()
                upper=hi.copy()
                lower[i]=upper[i]=z
                stack.extend([(lower,hi,level+1),(lo,upper,level+1)])
                tally['split']+=1
                continue
            a,b,c,d=lo
            m=prod(hi)
            v=[a,b,c,c,d,d,d,d]
            n=size(v)
            if w=='R':
                require(11*n>=5*m)
                tally['rank']+=1
            else:
                require(w[0]=='H' and w[1:].isdecimal())
                z=int(w[1:])
                require(17*a>=20*512 and hi[-1]<=z and 10*z<=17*512)
                require((15*z*z)**2*m<=(44*n)**2)
                for pos in (3,5,6,7):
                    right=v.copy()
                    right[pos]=z
                    require(11*size(right)>=5*m)
                tally['hybrid']+=1
                minA=min(minA,a)
                maxZ=max(maxZ,z)
        require(not stack)
    require((minA,maxZ,mx)==(604,870,27))
    require(tally==Counter(rank=8502,hybrid=2815,split=11305))
    print('Extremes',minA,maxZ)
    print('Depth',mx,'counts',sorted(tally.items()))

def main():
    require(size([1024]*8)==2**40)
    checks=0
    for a,b,c,d in combinations_with_replacement(range(1,9),4):
        v=[a,b,c,c,d,d,d,d]
        direct=sum((i^j^k)<c and max(i^j^l,i^k^l,j^k^l)<d for i,j,k,l in product(range(a),range(b),range(c),range(d)))
        require(direct==size(v))
        checks+=1
    print('Direct checks',checks)
    mode=181
    verify(Path(__file__).resolve().parent/'code'/f'{mode}-tree.txt',mode)

if __name__=='__main__':main()
