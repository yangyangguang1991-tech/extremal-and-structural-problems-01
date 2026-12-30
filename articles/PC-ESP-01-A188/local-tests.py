"""Independent support and polynomial-rank checks on eight sites."""
from itertools import combinations, permutations
from math import comb, prod
from fractions import Fraction as F

def det(t):
    if not t: return 1
    return sum((-1)**i * c * det([r[:i]+r[i+1:] for r in t[1:]])
               for i,c in enumerate(t[0]) if c)
def choose(k):
    return comb(4,k) if 0<=k<=4 else 0

assert [choose(i+1)*choose(i-1)-choose(i)**2 for i in range(5)]==[-1,-10,-20,-10,-1]
assert sum((3*m*m-20)**2 for m in range(-4,5))==2772
assert F(1,9)-F(16,60)+F(784,2772)==F(7,55)
assert sum((2*m+1)*(20-m*(m+1)) for m in range(-4,4))==0
for d in range(1,5):
    values=[det([[choose(k-i) for k in ks]for i in range(5-d)])for ks in combinations(range(9-d),5-d)]
    assert min(values)>0
    print('Lag',d,'minors',len(values),'smallest',min(values))

survivors=[]
for n in range(1,10):
    for omega in combinations(range(9),n):
        rows=[{j for j in range(5)if i+j in omega}for i in range(5)]
        if not all(rows):continue
        reached={0}
        for _ in range(4):reached|=set.union(*(rows[t]for t in reached))
        if len(reached)==5:continue
        if any(0<sum(k+d in omega for k in omega)<6-d for d in range(1,5)):continue
        survivors.append(''.join(map(str,omega)))
        if n<5:
            # Check a negative coefficient of each candidate inequality and
            # nonpositivity of every other coefficient, before substitution.
            q=[[choose(k-j)for k in omega]for j in range(5)]
            for j in range(1,4):
                dif=[sum(q[j-1][u]*q[j+1][v]-q[j][u]*q[j][v]for u,v in set(((a,b),(b,a))))
                     for a in range(n) for b in range(a,n)]
                if max(dif)<=0 and min(dif)<0:break
            else:raise ArithmeticError(omega)
assert survivors==['4','05','16','27','38','048','02468']
print('Support tests',*survivors)
