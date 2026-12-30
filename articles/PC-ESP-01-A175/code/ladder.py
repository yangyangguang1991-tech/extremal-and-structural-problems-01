"""Recompute the full cut test, including the cases where every site is active."""
from collections import Counter

def run(n):
    h=n//2
    top=(1<<n)-1
    def shift(x,j):
        return ((x<<j)|(x>>(n-j)))&top
    image=[shift(x,1)^shift(x,n-1)^shift(x,h) for x in range(top+1)]
    totals=Counter()
    for S in range(top+1):
        r=S.bit_count()
        if r not in (h,h+1):continue
        L=[x for x,a in enumerate(image) if not (x|a)&~S]
        dim=len(L).bit_length()-1
        if len(L)!=1<<dim:raise ValueError("subspace")
        masks={(x&image[y])^(y&image[x]) for x in L for y in L}
        D=0
        for v in masks:D |= v
        if bool(D)!=(r==h+1):raise ValueError("ordinary test")
        cuts=0
        a=(S-1)&S
        while a:
            if all((a&v).bit_count()%2==0 for v in masks):cuts+=1
            a=(a-1)&S
        if cuts%2:raise ValueError("cut pairing")
        totals[r,dim,D.bit_count(),cuts//2]+=1
    print(n,sorted(totals.items()))

for n in (8,10):run(n)
