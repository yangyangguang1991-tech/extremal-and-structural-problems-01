"""Check the lift as a complete permutation table, using successive CRT joins."""
from math import gcd,lcm,prod
def parts(n):
    d=2
    while d*d<=n:
        if n%d==0:
            t=1
            while n%d==0:t*=d;n//=d
            yield d,t
        d+=1
    if n>1:yield n,n
def join(pairs):
    r,m=0,1
    for a,q in pairs:
        r+=m*((a-r)*pow(m,-1,q)%q)
        m*=q
    return r
def test(q):
    group=[b for b in range(q) if gcd(b,q)==1]
    m=lcm(q,len(group))
    pp=dict(parts(q))
    assert len(group)==prod(t-t//p for p,t in pp.items())
    lifts=[]
    for b in group:
        u=join([(b%pp[p] if p in pp else 1,t) for p,t in parts(m)])
        assert u%q==b and gcd(u,m)==1
        lifts.append((pow(b,-1,q),u))
    for w in group:
        image={pow(w*r%q,u,q) for r,u in lifts}
        assert len(image)==len(group)
    return len(group)
for moduli in (range(3,221),[225,231,245,252,270,288,315,360,396,420,441,504,525,540,576,630,720,840,900,924,990,1024,1155,1260,1680,2310]):
    sizes=[test(q) for q in moduli]
    print('Moduli, last, permutations, entries',len(sizes),moduli[-1],sum(sizes),sum(t*t for t in sizes))
