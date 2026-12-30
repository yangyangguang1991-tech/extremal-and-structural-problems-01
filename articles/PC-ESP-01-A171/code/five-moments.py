"""Finite checks for weighted moments of five variables."""
from collections import Counter
from itertools import product, permutations
from math import gcd


def short_count(H):
    # Two positive end weights, one central weight, two negative weights.
    ends = Counter(tuple(a**j+b**j for j in (1,2,3))
                   for a,b in product(range(1,H+1),repeat=2))
    return sum(ends[tuple(4*(c**j+d**j)-6*e**j for j in (1,2,3))]
               for c,d,e in product(range(1,H+1),repeat=3))


def direct(H):
    count = 0
    for a,c,e,d,b in product(range(1,H+1), repeat=5):
        if a+b+6*e != 4*(c+d):
            continue
        if a*a+b*b+6*e*e !=4*(c*c+d*d):
            continue
        if a**3+b**3+6*e**3 != 4*(c**3+d**3):
            continue
        count += 1
        assert len(set((a,b,c,d,e))) == 1 or (a+b==2*e and c+d==2*e and abs(a-e)==2*abs(c-e))
    return count


def cone(H):
    ans = set()
    # Test the alternating quartic cone with the repeated-label locus removed.
    for v in permutations(range(-H,H+1),5):
        if sum(v[::2])==sum(v[1::2]) and sum(t**4 for t in v[::2])==sum(t**4 for t in v[1::2]):
            g = gcd(*v)
            ans.add(tuple(z//g for z in v))
    return len(ans)


if __name__ == '__main__':
    for H in range(1,43):
        value = short_count(H)
        assert value == H+4*sum(H-4*j for j in range(1,(H-1)//4+1))
        if H<=12:
            assert value==direct(H)
        if H in (4,5,10,12,20,42):
            print('box',H,'weighted total',value)
    print('quartic primitive signed directions in box 8',cone(8))
