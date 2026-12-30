"""A third coordinate system for the cubic code, using ninth roots and incidence lists."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb

def check(t):
    if not t:raise ArithmeticError("cubic certificate failed")

def multiply(x,y,f=0b1001001):
    r=0
    while y:
        if y&1:r^=x
        y>>=1
        x<<=1
        if x>=64:x^=f
    return r

# The original binary representation of gamma can be tested without generating words.
a=1
for i in range(42):a=multiply(a,2,0b1000011)
check(a==58)
R=range(64)
mul=[[multiply(x,y) for y in R]for x in R]
check(all(set(row)==set(R) for row in mul[1:]))
F=[x for x in R if mul[mul[x][x]][mul[x][x]]==x]
H={x^mul[2][y] for x,y in product(F,repeat=2)}
check(F==[0,1,8,9] and len(H)==16)
s=[mul[x][x]for x in R]
cube=[mul[x][s[x]]for x in R]
# Start with one vector in each direction, then solve for the radial parameter.
root={s[x]:x for x in R}
directions=[(1,x)for x in R]+[(0,1)]
classes=defaultdict(list)
for a,b in directions:
    norm=s[a]^mul[a][b]^mul[8][s[b]]
    check(norm!=0)
    for t2 in R[1:]:
        if mul[t2][norm] in H:
            t3=cube[root[t2]]
            word=tuple(mul[t3][cube[mul[a][x]^mul[b][y]]] for x,y in directions)
            classes[word].append((a,b,t2))
check(len(classes)==325 and all(len(v)==3 for v in classes.values()))
meet=defaultdict(list)
for t in range(65):
    cells=defaultdict(list)
    for j,w in enumerate(classes):
        cells[w[t]].append(j)
    check(len(cells)==21)
    for rows in cells.values():
        for pair in combinations(rows,2):
            meet[pair].append(t)
cap=Counter(map(len,meet.values()))
check(len(meet)==comb(325,2) and cap=={1:650,3:52000})
witness=Counter(tuple(t) for t in meet.values() if len(t)==3)
multi=Counter(witness.values())
check(set(witness)==set(combinations(range(65),3)) and multi=={1:41600,5:2080})
print("Eligible vectors",sum(map(len,classes.values())),"words",len(classes),"columns",len(directions))
print("Pairs by agreement count",sorted(cap.items()))
print("Triples by witness multiplicity",sorted(multi.items()))
for k in (3,5,7):
    n=4**k
    d=4**(k//2+1)
    print(k,n,d,1+(n-n//d)//3,n+1,(n+1)*(d-1)//3,n//d-2)
