"""Independent Pascal convolution. Run with assertions enabled."""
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

M = 8
P = 48
w = 8
paper = Path(__file__).with_name('paper.md').read_text('utf-8-sig')
# The four seed columns, the isolated cases and the period identity
# describe different objects. Read and verify them separately.
table, extension = paper.replace(r'\,', '').split('## Adding one row')
table = table.split('## Four direct progressions')[1]
word = r'\\mathtt\{([0-7]+)\}'
rows = re.findall(r'(?m)^(\d+)' + ('&'+word)*4 + r'(?:\\\\)?[ \t]*$', table)
bases = [31, 32, 47, 63]
assert [int(row[0]) for row in rows] == bases
records = {int(b): fields for b, *fields in rows}
isolated, period_note = extension.split('For the entry with $b=32$')
seeds = re.findall(word, isolated)
assert [len(s) for s in seeds] == [15, 16]
assert [check(digits(x)) for x in seeds] == [15, 17]
periods = re.findall(word, period_note)
assert len(periods) == 1 and len(periods[0]) == w
assert records[32][1] == periods[0]*2
cycle = digits(periods[0])
assert [row(cycle,i,True)[0] for i in range(4)] == [7,6,6,4]
assert row(cycle,4,True) == [0]*w
for b,letters in records.items():
    s,q,l,r=map(digits,letters)
    assert P%len(s)==P%len(q)==0 and len(l)==len(r)==w
    assert row(s,P,True)==s and row(q,w,True)==[0]*len(q)
    for a in (l,r):
        assert row(a,P,pad=True)==a
    if b%2:
        assert r==[3*j%8 for j in l]
    def top(n):
        def at(x,j):
            return x[j] if j<w else 0
        return [(s[j%len(s)]+q[j%len(q)]+at(l,j)+at(r,n-1-j))%M for j in range(n)]
    counts = [check(top(b+P*i)) for i in range(3)]
    print(b,*counts)
    if b in (47,63):
        for k in (0,1):
            n=b+P*k
            def lift(n):
                x = [0 if b==47 else 3-k]
                for u in top(n):
                    x.append((u-x[-1])%8)
                assert [x.count(j) for j in range(8)]==[(n+1)//8]*8
                return x
            small=lift(n)
            big=lift(n+96)
            assert big[:8]+big[104:]==small
            assert [big[8:104].count(j) for j in range(8)]==[12]*8
            print('Lift',n,small[8])
assert sorted(b%P for b in (bases+[48,64]))==[
    n for n in range(P) if n*(n+1)%(2*M)==0]
