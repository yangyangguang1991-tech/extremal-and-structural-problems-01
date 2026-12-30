"""Binomial convolution check of the two obstructions in Lin, Proposition S3."""
from math import comb
def count(modulus,n):
    cap=(n*(n+1)//2+modulus-1)//modulus
    bins=[0]*modulus
    levels=[0]*(n+1)
    def extend(a):
        levels[len(a)]+=1
        if len(a)==n:return
        # All new terms ending at this position, before adding its value.
        offsets=[sum(comb(j,h)*a[-h] for h in range(1,j+1))%modulus
                 for j in range(len(a)+1)]
        for t in range(modulus):
            col=[(t+x)%modulus for x in offsets]
            for x in col:bins[x]+=1
            if all(bins[x]<=cap for x in col):extend(a+[t])
            for x in col:bins[x]-=1
    extend([])
    print(modulus,n,cap,levels)
    return levels
assert count(14,7)==[1,14,195,2556,25050,106326,46692,0]
assert count(15,5)==[1,15,182,1152,552,0]
