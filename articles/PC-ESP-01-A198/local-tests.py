"""Test every starter entry, every unordered incidence and all three puncturings."""
from itertools import combinations
from collections import Counter
starter=[(0,2,41),(3,4,5),(12,25,22),(29,16,19),(36,40,10),(32,28,17),
         (37,23,18),(35,8,13),(15,39,33),(7,24,30),(31,38,6),(27,20,11),
         (1,9,21),(34,26,14)]
tab=[(3,4,1),(0,3,3),(22,16,6),(36,28,8),(18,8,10),(33,24,9),
     (31,20,11),(1,26,16),(38,11,14),(12,19,7),(40,17,18),(9,14,5),
     (12,16,4),(23,35,12),(36,17,19),(31,11,20),(39,7,9),(15,30,15),
     (18,35,17),(1,14,13)]
def check(test):
    if not test:raise ArithmeticError("incorrect incidence")
labels={x:i for i,triple in enumerate(starter) for x in triple}
check(sorted(labels)==list(range(42)))
for d,(a,b,gap) in enumerate(tab,1):
    found={u for u in range(41) if labels[u]==labels[(u+d)%41]}
    check(found=={a,b} and gap==min((a-b)%41,(b-a)%41))
print("Checked all 20 distances and their two starts.")
def symbol(row,col):
    return labels[(row-col)%41 if row!=41 else 41]
for n in (39,40,41):
    agreements=Counter()
    for i,j in combinations(range(42),2):
        witness=tuple(t for t in range(n) if symbol(i,t)==symbol(j,t))
        check(len(witness)<=2)
        if len(witness)==2:agreements[witness]+=1
    check(set(agreements)==set(combinations(range(n),2)))
    mult=Counter(agreements.values())
    if n==41:check(mult=={1:779,2:41} and sum(agreements.values())==861)
    print("Positions",n,"agreements of size two",sum(agreements.values()),"multiplicities",sorted(mult.items()))
