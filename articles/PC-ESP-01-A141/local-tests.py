from itertools import combinations_with_replacement as bags
from math import comb
def number(caps):
    totals=[1]
    for i in range(1,len(caps)+1):
        totals.append(sum((-1)**(i-j-1)*comb(caps[j]+1,i-j)*totals[j] for j in range(i)))
    return totals[-1]
def count(m,N,end=None):
    return number([j*N//m for j in range(m if end is None else end)])
def order(g,p):
    return next(i for i in range(1,p) if pow(g,i,p)==1)
for n,p,a,b,total in [(17,71,7,69,2330445),(19,61,2,59,3998272),(19,67,2,63,6835972)]:
    assert order(a,p)==order(b,p)==p-1
    assert total==count(n,p-1,(n-1)//2)
    print('prefixes',n,p,total)
for p,expected in [(67,58457312),(71,96630449)]:
    assert order(4,p)==(p-1)//2
    cells=[count(10-j,(p-1)//2) for j in range(11)]
    assert sum(cells)==expected
    print('square subgroup',p,order(2,p),order(4,p),cells)
# Fix one nonzero element of an odd solution to one, then meet in the middle.
def key(a,p,exps):
    return tuple(sum(pow(t,d,p) for t in a)%p for d in exps)
V={}
for a in bags(range(1,23),4):
    V.setdefault(key(a,23,(1,3,5,7)),[]).append(a)
orbit=set()
for t in V:
    for a in V[t]:
        for b in V.get(tuple((-x-1)%23 for x in t),[]):
            for c in range(1,23):
                orbit.add(tuple(sorted(c*v%23 for v in (1,)+a+b)))
assert len(orbit)==22 and (1,1,1,3,8,11,11,16,17) in orbit
print('size nine solutions',len(orbit))
E={}
for a in bags(sorted({x*x%19 for x in range(19)}),5):
    t=key(a,19,(1,2,3,4))
    if t in E:
        assert set(a).isdisjoint(E[t])
        print('two square multisets modulo 19',a,E[t])
        break
    E[t]=a
else:
    raise AssertionError("Missing even control")
