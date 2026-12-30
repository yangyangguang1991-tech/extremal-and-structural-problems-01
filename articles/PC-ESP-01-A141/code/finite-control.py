"""Independent odd power-sum collision enumeration on nonzero residues modulo 23."""
from itertools import combinations_with_replacement as cmb
from collections import defaultdict
from math import prod
p=23
v={x:tuple(pow(x,j,p) for j in (1,3,5,7)) for x in range(1,p)}
def moments(t):
    return tuple(sum(a)%p for a in zip(*(v[x] for x in t)))

def check():
    heads=defaultdict(list)
    for t in cmb(range(1,p),4):
        heads[moments(t)].append(t)
    sol=set()
    for s in cmb(range(1,p),5):
        for t in heads[tuple((-x)%p for x in moments(s))]:
            if t[-1]<=s[0]:
                a=t+s
                if prod(a)%p==0 or any(p-x in a for x in a):
                    raise ArithmeticError(a)
                sol.add(a)
    expected=(1,1,1,3,8,11,11,16,17)
    orbit={tuple(sorted(c*x%p for x in expected)) for c in range(1,p)}
    if sol!=orbit or len(orbit)!=22:
        raise ArithmeticError("incorrect orbit")
    print(len(sol),min(sol))

if __name__=="__main__":
    check()
