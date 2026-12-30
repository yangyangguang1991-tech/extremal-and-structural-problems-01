"""Pascal convolution and finite counts for three primes. Run with assertions enabled."""
from math import comb
from collections import Counter
from pathlib import Path
from functools import lru_cache
import re

if not __debug__:
    raise RuntimeError('Enable assertions')

@lru_cache(None)
def coeff(i):
    return [(k, comb(i, k) % M) for k in range(i+1) if comb(i,k) % M]

def row(x, i, period=False, pad=False):
    def at(j):
        if period:
            return x[j % len(x)]
        if j < len(x):
            return x[j]
        return 0
    n = len(x) if period or pad else len(x)-i
    return [sum(c*at(j+k) for k,c in coeff(i)) % M for j in range(n)]

def check(x):
    n = len(x)
    count = Counter(a for i in range(n) for a in row(x,i))
    assert len(count)==M and len(set(count.values()))==1
    return count[0]

def digits(x):
    return [int(t) for t in x]


for M in (11,13):
    coeff.cache_clear()
    for n in range(1,6*M+1):
        if n%M not in (0,M-1) or (n%3==0 and n%M):
            continue
        u=int(n%3==0)
        def value(i,j):
            h=n-1-i-j
            return (-1)**i * (j-h,h-i+u,i-j-u)[(2*j+h)%3]%M
        top=[value(0,j) for j in range(n)]
        for i in range(n):
            assert row(top,i)==[value(i,j) for j in range(n-i)]
        check(top)
    print('Direct checks up to',6*M)
    seeds=([(21,66,1,10,[0,8,5,5,8,7],[0,4,7,7,4,4,7,7,4,0,0,0,7,4,4,7,7,4,4,7,0,0]),
            (54,66,7,1,[10,4],[2,9])] if M==11 else
           [(12,78,2,1,[6,5],[7,6]),
            (51,156,3,2,[8],[9,0,4,5,11,7,8,0,5,6,2,8]),
            (129,156,6,2,[8],[1,5,6,5,0,8,7,8,12,0,0,0])])
    last=max(x[1] for x in seeds)
    for n in range(1,last+1):
        assert (n%3==0 and n%M==M-1)==any(n%p==b for b,p,*_ in seeds)
    for b,p,c,d,l,x in seeds:
        w=len(l)
        assert b>=d+2*w-1
        if p<156:
            s=[((1,-2,1)[j%3]*j+(c,b-1,1-b-c)[j%3])%M for j in range(p)]
            q=[x[j%len(x)] for j in range(p)]
        else:
            s=[(2*j+1-b+x[j%12])%M for j in range(p)]
            q=[(-1)**j*c*(2*j+1-b)%M for j in range(p)]
        assert row(s,p,True)==s and row(q,d,True)==[0]*p
        assert row(l,p,pad=True)==l
        def side(j):
            return l[j] if j<w else 0
        def test(n):
            return check([(s[j%p]+q[j%p]+side(j)-side(n-1-j))%M for j in range(n)])
        print('Counts',M,b,*(test(b+p*i) for i in range(3)))


# Each string is a list of single residues in reading order.
def cells(n, w, u, a, b):
    row = [((2*j + 1 - n)*w[j%4] + u[j%16]) % 17 for j in range(n)]
    for j, val in enumerate((a, b)):
        row[j] = (row[j] + val) % 17
        row[n-1-j] = (row[n-1-j] - val) % 17
    hist = [0]*17
    for size in range(n, 0, -1):
        assert len(row) == size
        for x in row:
            hist[x] += 1
        row = [(x + y) % 17 for x, y in zip(row, row[1:])]
    assert hist == [n*(n+1)//34]*17
    return hist[0]


table = [
    (1, '1111', '33363CCE355EBEEE', 1, 6),
    (2, 'B8B8', '090358C50C59CE08', 5, 7),
    (3, '1111', '98492D4598CD4F8D', 13, 3),
    (4, '1111', '0000000000000000', 0, 0),
    (5, '1111', '93E8B63106B0GEB6', 5, 6),
    (6, '7C7C', '2F02FE21G60B1GF3', 9, 11),
    (7, '1111', 'B3E3E64G66D4BB1D', 2, 3),
    (8, '1111', '0000000000000000', 0, 0),
    (9, 'C77C', '0064DB009B6D4B68', 15, 13),
    (10, 'B8B8', 'C85A07C957D70A4A', 13, 12),
    (11, '1111', 'G412G1FGD1EB7A63', 6, 5),
    (12, '1111', '0000000000000000', 0, 0),
    (13, '1111', 'A439289F8ED79008', 13, 12),
    (14, 'B8B8', '0E1F240DF2G30G01', 9, 14),
    (15, '1111', '37A6224DFFB7AEE3', 0, 3),
    (16, '1111', '0000000000000000', 0, 0),
]
assert [v[0] for v in table] == list(range(1, 17))
for k, slopes, offsets, a, b in table:
    assert len(slopes) == 4 and len(offsets) == 16
    w = [int(x, 17) for x in slopes]
    u = [int(x, 17) for x in offsets]
    start = 17*k - 1
    assert start >= 5 and 0 <= a < 17 and 0 <= b < 17
    for j in range(16):
        assert w[j%4] == w[(start-1-j)%4]
        assert (u[j] + u[(start-1-j)%16]) % 17 == 0
    slope = w[:]
    for i in range(17):
        assert all(slope) and (2*slope[1] + b) % 17
        slope = [(x + y) % 17 for x, y in zip(slope, slope[1:] + slope[:1])]
    assert slope == [(x+y) % 17 for x,y in zip(w, w[1:] + w[:1])]
    seq = [((2*j+1-start)*w[j%4] + u[j%16]) % 17 for j in range(272)]
    pair = [a, b]
    for i in range(1, 275):
        seq = [(x+y) % 17 for x, y in zip(seq, seq[1:] + seq[:1])]
        pair = [(pair[0]+pair[1]) % 17, pair[1]]
        if i == 2:
            anchor = seq[:]
        if i == 272:
            assert pair == [a, b]
    assert seq == anchor
    counts = [cells(start + 272*t, w, u, a, b) for t in range(4)]
    print('Counts', 17, start, *counts)
