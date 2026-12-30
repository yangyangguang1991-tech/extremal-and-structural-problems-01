"""Independent short-orbit test. Run with Python 3.10+ and assertions enabled."""
from math import gcd
from itertools import combinations

def short_orbits():
    words=0
    hits=[]
    for k in range(3,32):
        for t in range(5):
            for indices in combinations(range(1,k),t):
                words+=1
                a=1
                for j in indices:a=2**j-a
                m=a
                q=2**k+(-1)**t
                g=gcd(m,q)
                m//=g
                q//=g
                if q<3:continue
                row=[]
                x=m
                for _ in range(k):
                    row.append(x)
                    v=(2*x)%q
                    x=min(v,q-v)
                if x!=m or len(set(row))<k or min(row)!=m or 2*sum(row)>3*q:continue
                assert 2*max(row)<q and gcd(m,q)==1
                hits.append((k,q,m,sum(row)))
    assert words==206364 and len(hits)==len(set(hits))==114
    outside=[r for r in hits if not ((r[2] in (1,3)and abs(r[1]-2**r[0])==1)or(r[2]==1 and abs(3*r[1]-2**r[0])==1))]
    assert outside==[(5,33,5,49)]
    passing={r for r in hits if r[1]!=2**r[0]+1}
    table=set()
    for k in range(3,32):
        n=2**k-1
        table.add((k,n,1,n-1))
        if k>=5:
            if k%2:table.add((k,n,3,3*(n-3)//2))
            q=(2**k-(-1)**k)//3
            table.add((k,q,1,3*(q-1)//2))
    assert passing==table
    print('Short orbits',words,len(hits),len(table),outside)

if __name__=='__main__':
    short_orbits()
