"""Check local recurrences over the integers before reducing residues."""
from collections import Counter

if not __debug__:
    raise RuntimeError('Enable assertions')

def value(i,j,h):
    return (-1)**i * (j-h,h-i,i-j)[(j-i)%3]

valid = 0
cells = 0
for n in range(1,326,3):
    freq = Counter()
    for i in range(n):
        for j in range(n-i):
            h = n-1-i-j
            a = value(i,j,h)
            if i:
                assert a==value(i-1,j+1,h)+value(i-1,j,h+1)
            assert a==-value(i,h,j)
            freq[a] += 1
            cells += 1
    for m in range(1,56,2):
        if n % m and (n+1) % m:
            continue
        hist = [0]*m
        for x,c in freq.items():
            hist[x%m] += c
        assert all(2*m*j == n*(n+1) for j in hist)
        valid += 1
print('Integer cells checked',cells)
print('Histograms checked',valid)
assert valid==318
