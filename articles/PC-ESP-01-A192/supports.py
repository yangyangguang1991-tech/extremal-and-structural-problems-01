"""Enumerate sparse binary supports and test the eight-site extremizers."""
from itertools import combinations
from collections import Counter

if not __debug__:
    raise RuntimeError("Use regular Python with assertions enabled.")

def sparse():
    # Translate a word to zero. Enumerate every compatible clique, with no size cutoff.
    counts = Counter()
    def walk(rows, points):
        e = {x^y for x,y in combinations(rows,2) if (x^y).bit_count() == 5}
        counts[len(rows),len(e)] += 1
        assert len(e) <= 2
        for i,x in enumerate(points):
            walk(rows+(x,), [y for y in points[i+1:] if (x^y).bit_count() >= 5])
    walk((0,), [x for x in range(256) if x.bit_count() >= 5])
    assert counts == Counter({(1,0):1,(2,0):37,(2,1):56,(3,2):840,(4,2):280})
    words = [0, 0b11111000, 0b11000111]
    good = []
    for s in range(256):
        pairs = [(x,y) for x,y in combinations(words,2) if (x^y)&~s == 0]
        if s.bit_count() <= 4:
            assert not pairs
        if s.bit_count() != 5 or not pairs:
            continue
        assert len(pairs) == 1
        x,y = pairs[0]
        assert x^y == s
        present = {v&s for v in words}
        for j in range(1,s):
            if j&s == j:
                assert ((x&j)|(y&(s^j))) not in present or ((y&j)|(x&(s^j))) not in present
        good.append(format(s,'08b'))
    assert len(good) == 2
    print("Supports by size and number of distance-five masks", sorted(counts.items()))
    print("Sharp masks", good)
    rectangle = [0, 15, 240, 255]
    signs = [1, 1, 1, -1]
    total = Counter()
    for s in range(256):
        if s.bit_count() not in (4,5):
            continue
        mat = Counter()
        for x,a in zip(rectangle,signs):
            for y,b in zip(rectangle,signs):
                if not (x^y)&~s:
                    mat[x&s,y&s] += a*b
        total[s.bit_count(),any(i!=j and v for (i,j),v in mat.items())] += 1
    assert total == Counter({(4,False):70,(5,False):48,(5,True):8})
    print("Rectangle by size and off-diagonal activity", sorted(total.items()))

if __name__ == '__main__':
    sparse()
