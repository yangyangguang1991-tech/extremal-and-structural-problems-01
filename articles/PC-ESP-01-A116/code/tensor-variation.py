"""Distances between two mixtures of normalized qubit powers."""
from fractions import Fraction as F
from math import comb

p=[F(2,3),F(4,5),F(8,9),F(1)]
first=[F(1,2),F(0),F(1,4),F(1,4)]
second=[F(1,4),F(1,4),F(1,2),F(0)]
diff=[x-y for x,y in zip(first,second)]
assert sum(first)==sum(second)==1 and sum(map(abs,diff))==1
def dist(n):
    nums=[0]*(n+1)
    for r,q in zip(p,diff):
        for k in range(n+1):
            nums[k]+=q*comb(n,k)*r**k*(1-r)**(n-k)
    assert sum(nums)==0
    return sum(map(abs,nums))/2
last=0
for n in [1,2,4,8,16,32,64,128,256,512,1024]:
    tv=dist(n)
    assert last<=tv<=F(1,2)
    last=tv
    print(n,format(float(tv),".10f"))
assert last>F(499,1000)
