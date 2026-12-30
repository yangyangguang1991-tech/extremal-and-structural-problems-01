"""Check the first cubic failures by two independent finite enumerations.

Python 3.11 or later. The local criterion and the infinite product
parametrization are proved in the article. This test checks their use.
"""
from itertools import combinations_with_replacement
from math import isqrt

def from_moments(limit):
    pairs = {}
    a = 1
    while a**3 <= limit:
        for b in range(a, isqrt(limit//a)+1):
            for d in range(b, limit//(a*b)+1):
                # 0 is the smallest of the six entries. Match the first
                # and second moments, without the product parametrization.
                h = a+b+d
                delta = 2*(a*a+b*b+d*d)-h*h
                if delta < 0:
                    continue
                root = isqrt(delta)
                if root*root != delta or (root+h)%2:
                    continue
                x = (h-root)//2
                y = h-x
                assert 0 < x <= y and x*x+y*y == a*a+b*b+d*d
                assert x*y == a*b+b*d+a*d
                pairs.setdefault(a*b*d, set()).add(((0,x,y),(a,b,d)))
        a += 1
    return pairs

def from_products(limit):
    factors = []
    u = 1
    while 4*u**3 <= limit:
        v = u
        while 2*u*v*(u+v) <= limit:
            factors.append((u,v,u*v*(u+v)))
            v += 1
        u += 1
    pairs = {}
    for i,l,A in factors:
        for j,k,B in factors:
            if A*B > limit:
                continue
            # Both orders for j,k are needed when the two factors differ.
            for r,s in {(j,k),(k,j)}:
                a,b = i*r,l*s
                x,y = a+b+i*s,a+b+l*r
                d = (i+l)*(r+s)
                value = (tuple(sorted((0,x,y))),tuple(sorted((a,b,d))))
                pairs.setdefault(A*B,set()).add(value)
    return pairs

def residue_check(modulus):
    buckets = {}
    for a,b,d in combinations_with_replacement(range(modulus),3):
        coeff = ((a+b+d)%modulus, (a*b+a*d+b*d)%modulus)
        buckets.setdefault(coeff,set()).add((-a*b*d)%modulus)
    return {(x-y)%modulus for row in buckets.values() for x in row for y in row}

def main():
    limit = 10000
    a = from_moments(limit)
    assert a == from_products(limit)
    assert residue_check(4) == {0}
    assert residue_check(27) == {c for c in range(27) if c%9 in {0,3,6,4,5}}
    allowed = [c for c in range(1,limit+1) if c%4==0 and c%9 in {0,3,6,4,5}]
    assert set(a) <= set(allowed)
    simple = {c for c in a if any(len(set(x+y))==6 for x,y in a[c])}
    assert min(a) == 4 and min(simple) == 12
    assert min(set(allowed)-set(a)) == 48
    assert min(set(allowed)-simple) == 4
    assert ((0,4,5),(1,2,6)) in a[12]
    assert [c for c in allowed if c<=48] == [4,12,24,32,36,40,48]
    print("Distinct integral differences",len(a),"through",limit)
    print("Normalized pairs",sum(map(len,a.values())))
    print("First failure with multiplicities",min(set(allowed)-set(a)))
    print("First failure with simple roots",min(set(allowed)-simple))
    print("Least simple integral difference",min(simple))
    for c in allowed:
        if c<=68:
            print(c,sorted(a.get(c,[])))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
