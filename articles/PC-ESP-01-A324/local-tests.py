"""Arithmetic sizes of the Dirichlet-character decomposition. Python 3.10+."""
from math import gcd,lcm,prod
def factors(n):
    out=[]
    for p in range(2,n+1):
        if p*p>n: break
        if n%p: continue
        r=1
        while not n%p: r*=p;n//=p
        out.append((p,r))
    if n>1: out.append((n,n))
    return out
def phi(n):
    return prod(r-r//p for p,r in factors(n))
def exponent(q):
    return lcm(*(r//4 if p==2 and r>=8 else r-r//p for p,r in factors(q)))
def totals(n):
    single=odd=multi=blocks=wide=0
    for q in range(3,n+1):
        count=phi(q)//2
        g=gcd(q,exponent(q))
        b=max(1,phi(g)//2)
        assert count%b==0
        odd+=count
        if b==1:
            single+=1
        else:
            multi+=count
            blocks+=count//b
            wide=max(wide,b)
    return single,n-2-single,odd,multi,blocks,wide
assert totals(8192)==(5992,2198,10200804,2288780,642754,729)
print("Singleton moduli, others, total odd, nonsingleton odd, nonsingleton blocks, width")
for n in [8192,16384,32768]:print(n,*totals(n))
print("The last two rows count dimensions only and do not certify ranks.")
