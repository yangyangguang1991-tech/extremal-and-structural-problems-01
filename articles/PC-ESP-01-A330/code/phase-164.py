"""Rational phase and triangle constraints. Run beside the candidate JSON file."""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from functools import lru_cache

file = Path(__file__).with_name("164-results.json")
records = json.loads(file.read_text(encoding="utf-8-sig"))["results"]
L,H=F(333,106),F(355,113)
def atan(m,n):
    return sum(F((-1)**i,(2*i+1)*m**(2*i+1)) for i in range(n))
assert L<16*atan(5,8)-4*atan(239,9)
assert 16*atan(5,9)-4*atan(239,8)<H

def sinc2(t):
    return 1-t/6+t*t/120
@lru_cache(None)
def upper(q,r):
    t=(H*r/q)**2
    den=sinc2(t)-t**3/5040
    assert den>0
    return sinc2((L/q)**2)/(r*den)
@lru_cache(None)
def deficit(q,d):
    t=(L*d/q)**2
    return t/2-t*t/24+t**3/720-t**4/40320

def check(q,A):
    T=[a for a in A if gcd(q,a)==1]
    assert 1 in T and q%2
    C={}
    for a in T:
        s={b:(a*pow(b,-1,q)+q//2)%q-q//2 for b in T if b!=a}
        assert min(map(abs,s.values()))>=2
        S=sum(upper(q,abs(r)) for r in s.values())
        if S<1:
            return "row"
        for b,v in s.items():
            r=abs(v)
            bound=(S-1)*(S+1-F(2,r))*r/2
            C[a,b]={x for x in range(q) if
                deficit(q,abs((2*a*x+v-1+q*(v<0))%(2*q)-q))<=bound}
            if not C[a,b]:
                return "pair"
    while True:
        changed=False
        for (a,b),old in list(C.items()):
            new={x for x in old if (-x)%q in C[b,a] and all(
                any((z-x)%q in C[b,c] for z in C[a,c]) for c in T if c not in (a,b))}
            if not new:
                return "consistency"
            if new!=old:
                C[a,b]=new
                changed=True
        if not changed:
            break
    assert q==2**len(A)-1 and A==[2**i for i in range(len(A))]
    h=(q+1)//2
    for (a,b),x in C.items():
        assert x=={(h//a-h//b)%q}
    return "binary"

from collections import Counter
counts=Counter()
survivors=[]
for row in records:
    q=row["q"]
    v=check(q,row["A"])
    counts[v]+=1
    if v=="binary":
        survivors.append(q)
assert sorted(survivors)==[63,127]
print(json.dumps({"orbits":len(records),"outcomes":counts,"periods":sorted(survivors)},sort_keys=True))
