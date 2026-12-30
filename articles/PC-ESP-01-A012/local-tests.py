"""Split each ordered six-term sum into two triples, then convolve."""
from itertools import product
from math import comb
from collections import Counter, defaultdict
from fractions import Fraction as Q

def collision(H,E):
    d=[1]+[0]*6
    for _ in range(H):
        d=[sum(comb(n,j)**2*d[n-j] for j in range(n+1)) for n in range(7)]
    rad=1+6*H**max(E)
    values=[sum(x**e*rad**j for j,e in enumerate(E)) for x in range(1,H+1)]
    groups=Counter(tuple(sorted(t)) for t in product(range(H),repeat=3))
    triples=[(sum(values[x] for x in t),sum(8**x for x in t),w) for t,w in groups.items()]
    # Each base-eight digit records one value's multiplicity, with no carry.
    states={}
    moments=Counter()
    for x,i,a in triples:
        for y,j,b in triples:
            if i+j not in states:states[i+j]=[x+y,0]
            state=states[i+j]
            assert state[0]==x+y
            state[1]+=a*b
            moments[x+y]+=a*b
    assert sum(moments.values())==H**6
    assert len(states)==comb(H+5,6) and sum(w*w for k,w in states.values())==d[6]
    off=sum(v*v for v in moments.values())-d[6]
    multiplets=defaultdict(list)
    for x,(k,w) in states.items():
        if moments[k]>w:multiplets[k].append((x,w))
    stats=Counter()
    for group in multiplets.values():
        for x,a in group:
            for y,b in group:
                if x==y:continue
                v=[((x>>i)&7,(y>>i)&7) for i in range(0,3*H,3)]
                stats[sum(min(r,s) for r,s in v),sum(r!=s for r,s in v)]+=a*b
    assert off==sum(stats.values())
    assert d[6]=={20:31397827200,13:1913068729}[H]
    if H==20:
        assert stats=={(0,6):72000,(0,8):583200,(0,9):518400,(0,10):3110400,(0,12):6220800,(1,10):31104000}
        assert all(sum(i**j for i in [1,6,7,8,14,15])==sum(i**j for i in [2,3,9,10,11,16]) for j in E)
    else:assert not stats
    print(H,E,d[6],off,sorted(stats.items()))
collision(20,(1,2,3,4))
collision(13,(1,2,3,5))
collision(13,(2,3,4,5))
a,A,b,B,u,v=[Q(x,10**6) for x in [451801,451802,346680,346681,894428,1154701]]
assert 24*a**4<1<24*A**4 and 24*b**3<1<24*B**3 and u*u*5>4 and v*v*3>4
assert 6*a>4*B and 2*B<u and B+Q(1,4)<u
assert max(2*A+u,3*A+Q(1,4),B+v,2*B+Q(1,2),3*B)<4*a
assert 4*A<Q(3,2)+b and 4+4*A<Q('5.80721')
print("Rational exponent tests passed.")
# Numerator of G'/G - F'/F for the distinct-value witness.
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            r[i+j]+=x*y
    return r
def pol(roots):
    r=[1]
    for x in roots:r=mul(r,[-x,1])
    return r
def der(f):return [i*x for i,x in enumerate(f) if i]
def sub(p,q):
    r=[Q(x)-y for x,y in zip(p,q)]
    while r and not r[-1]:r.pop()
    return r
def rem(f,g):
    while len(f)>=len(g):
        r=Q(f[-1],g[-1])
        f=sub(f,[0]*(len(f)-len(g))+[x*r for x in g])
    return f
f=pol([1,6,7,8,14,15])
g=pol([2,3,9,10,11,16])
D=sub(g,f)
assert 1<=len(D)<=2
t=sub(mul(der(g),f),mul(der(f),g))
assert len(t)==5+len(D)
a,b=t,der(t)
while b:a,b=b,rem(a,b)
assert len(a)<=2
print("G-F",*[int(x) for x in D],"degree of numerator",len(t)-1,"repeated-root excess",len(a)-1)
