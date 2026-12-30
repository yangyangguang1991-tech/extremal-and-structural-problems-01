"""Exact containment in both directions for two monomial ideals."""
import json
x=(1,0,0,0)
y=(0,1,0,0)
z=(0,0,1,0)
xy=tuple(a+b for a,b in zip(x,y))
def member(m, generators):
    return any(all(i>=j for i,j in zip(m,g)) for g in generators)
def included(left,right):
    return all(member(m,right) for m in left)
A=(xy,z,y)
B=(y,z)
C=(x,y,z)
if not (included(A,B) and included(B,A) and included(B,C) and not included(C,B)):
    raise ArithmeticError("containment comparison failed")
print(json.dumps(dict(global_equal_plane=True,local_proper_subset=True,free_coordinates_global=2,free_coordinates_local=1)))
