"""Build the projective code, then test the rectangle obstruction at every cut."""
from itertools import product, combinations
from collections import Counter
def require(test):
    if not test: raise ArithmeticError("failed support test")
base=[(x,1) for x in range(7)]+[(1,0)]
rows=sorted({tuple(pow(a*x+b*y,3,7) for x,y in base) for a,b in product(range(7),repeat=2) if a or b})
require(len(rows)==16)
hist=Counter()
wit=Counter()
tests=0
for x,y in combinations(rows,2):
    m=tuple(i for i in range(8) if x[i]==y[i])
    hist[len(m)]+=1
    if len(m)!=3:continue
    wit[m]+=1
    left=[i for i in range(8) if i not in m]
    S={tuple(z[i] for i in left) for z in rows}
    require(len(S)==16)
    for mask in range(1,31):
        z=tuple(x[i] if mask>>j&1 else y[i] for j,i in enumerate(left))
        require(z not in S)
        tests+=1
require(hist=={1:8,3:112})
require(len(wit)==56 and set(wit.values())=={2})
print("Rows",len(rows),"pair counts",sorted(hist.items()),"triples",len(wit),"absent crosses",tests)
