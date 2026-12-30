"""Enumerate primal incidences from the connected sum of two cross polytopes."""
from itertools import product
from collections import Counter
def check(test):
    if not test:raise ArithmeticError("incidence check failed")

def facet(side,signs):
    return frozenset(i+(3*side if bit else 0) for i,bit in enumerate(signs))

vertices=[facet(side,s) for side in (1,2) for s in product((0,1),repeat=3) if any(s)]
neighbors={x:[y for y in vertices if len(x&y)==2] for x in vertices}
check(len(set(vertices))==14 and all(len(row)==3 for row in neighbors.values()))
polygon={i:sum(i in T for T in vertices) for i in range(9)}
check(Counter(polygon.values())=={4:6,6:3})
all_square=[]
for x in vertices:
    if all(polygon[t]==4 for t in x):
        all_square.append(sorted(x))
        new=[next(iter(y-x)) for y in neighbors[x]]
        check(sorted(new)==[0,1,2])
        check(frozenset(new) not in vertices)
        for i in range(3):check(any(set(new)-{i}<=s for s in vertices))
check(len(all_square)==2)
print("Vertices",len(vertices),"edges",sum(map(len,neighbors.values()))//2)
print("Polygons by length",sorted(Counter(polygon.values()).items()))
print("Only squares at",all_square)
