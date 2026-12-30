"""Verify all initial vectors for the difference identity with binomial coefficients."""
from math import comb
from collections import Counter

for pre,period,linpre,linperiod,unit,sides in (
    ("4553","311250","2113","355410",5,[12,24,8,20]),
    ("2342","045012042342","","234204501204",1,[3,15,27]),
    ("0412","155442152445","0412","155442152445",1,[11,23])):
    def word(x,w):
        return [int(i)for i in (x+w*40)[:64]]
    row=word(pre,period)
    assert row==[unit*v%6 for v in word(linpre,linperiod)]
    def entry(a,b):
        return sum(comb(a,j)*row[b+j] for j in range(a+1))%6
    def show(h):
        return ''.join(str(entry(h,j))for j in range(16))
    assert show(4)==show(16)
    print(pre,show(4))
    counts=Counter(entry(i,j)for i in range(4,16)for j in range(4,16))
    assert all(counts[x]==24 for x in range(6))
    for n in sides:
        counts=Counter(entry(i,j) for i in range(n)for j in range(n-i))
        assert all(counts[x]*12==n*(n+1)for x in range(6))
        print(n,*[counts[x]for x in range(6)])
assert [n for n in range(12)if n*(n+1)%12==0]==[0,3,8,11]
