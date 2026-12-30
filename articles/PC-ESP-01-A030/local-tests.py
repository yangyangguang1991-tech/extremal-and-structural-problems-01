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

M = 10
P = 60
w = 5
paper = Path(__file__).with_name('paper.md').read_text('utf-8-sig')
items = re.findall(r'\\mathtt\{([0-9]+)\}', paper.replace('\\,',''))
records = {}
bases = [15,19,20,24,35,39,40,44,55,59,60,64]
assert len(items)==52
assert check(digits(items[48]))==1
for i,b in enumerate(bases):
    records[b]=items[4*i:4*i+4]
for b,letters in records.items():
    s,q,l,r=map(digits,letters)
    assert P%len(s)==P%len(q)==0 and len(l)==len(r)==w
    assert row(s,P,True)==s and row(q,w,True)==[0]*len(q)
    for a in (l,r):
        assert row(a,P,pad=True)==a
    def top(n):
        def at(x,j):
            return x[j] if j<w else 0
        return [(s[j%len(s)]+q[j%len(q)]+at(l,j)+at(r,n-1-j))%M for j in range(n)]
    counts = [check(top(b+P*i)) for i in range(3)]
    print(b,*counts)
assert sorted(b%P for b in bases)==[
    n for n in range(P) if n*(n+1)%(2*M)==0]
