"""Interval-column rank through 9000, by vectorized congruences and batched elimination."""
from concurrent.futures import ProcessPoolExecutor
import csv
from math import isqrt
from pathlib import Path
import numpy as np
def check(record):
    p,q,n,h,r=record
    assert p*p==q and n==r==(p+1)//2 and n<=h<=p
    # Reorder the coordinates. Each new basis vector is indexed by
    # the highest nonzero bit. Cache xor combinations of six pivots.
    piv={}
    cache={}
    def insert(z):
        while z:
            k=z.bit_length()-1
            if k not in piv:
                piv[k]=z
                return
            j=max(0,k-5)
            sig=z>>j
            key=(j,sig)
            a=cache.get(key)
            if a is None:
                a=0
                for i in range(k,j-1,-1):
                    if ((z^a)>>i)&1:
                        if i not in piv:break
                        a^=piv[i]
                if i<j+1:cache[key]=a
            z^=a
        raise ValueError(p)
    insert((1<<h)-1)
    x=np.arange(h,dtype=np.int32)
    for start in range(1,n,80):
        a=np.arange(start,min(n,start+80),dtype=np.int32)[:,None]
        s=np.array([(pow(int(t),p-1,q)-1)//p for t in a[:,0]],dtype=np.int32)[:,None]
        cols=np.packbits(((x-s)*a-1)%p<a,axis=1,bitorder='little')
        for y in cols:insert(int.from_bytes(y.tobytes(),'little'))
        if len(cache)>20000:cache.clear()
    assert len(piv)==r
    return r
if __name__=="__main__":
    with Path("rank9000.csv").open(encoding='utf-8-sig') as f:
        T=list(csv.reader(f))[1:]
    rows=[tuple(map(int,t)) for t in T]
    assert [t[0] for t in rows]==[p for p in range(3,9001,2) if all(p%k for k in range(3,isqrt(p)+1,2))]
    with ProcessPoolExecutor(4) as pool:
        answers=list(pool.map(check,rows,chunksize=3))
    print(len(answers),sum(answers),rows[-1][0])
    assert len(answers)==1116 and sum(answers)==2337452
