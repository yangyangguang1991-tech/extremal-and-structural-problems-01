"""Exact cycle bounds. Run under Python 3.10 or later."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt

def counts(d):
    a=factorial(d-1)
    b=min(a,2**(d-1))
    c=min(a,b+(d-1)*3**(d-2))
    return a,b,c

def source(n,N,s,D,E,R):
    e,f=s.numerator,s.denominator
    assert Q(11,7)**f < Q(N,2)**(f-e)
    assert N**e*D**f>1 and D**3<E**2 and Q(N,2)**e*R**f>1
    total=0
    for d in range(2,n+1):
        a,b,c=counts(d)
        total+=comb(n,d)*(D+(b-1)*E+(c-b)*R**2+(a-c)*R**3)
    print('Original',n,N,total)
    return total
assert source(11,9000,Q(473,500),Q(182,10**6),Q(246,10**8),Q(351,10**6))==Q(187199131914335189,200000000000000000)
assert source(10,5000,Q(47,50),Q(334,10**6),Q(611,10**8),Q(640,10**6))<Q(74,100)
assert Q(11,7)**11<Q(33,20)**10
def sharpen(n,N):
    assert N>=2048
    D=Q(33,20*N)
    R=Q(22,7*N)
    u=D**3*10**36
    E=Q(1+isqrt(u.numerator//u.denominator),10**18)
    assert E**2>D**3 and E<D
    total=0
    for d in range(2,n+1):
        a,b,c=counts(d)
        def cost(x,t):
            return x+(b-1)*t+(c-b)*min(t,R**2)+(a-c)*min(t,R**3)
        values=[cost(E,E)]
        for x in [E,D,D**3/R**2,D**3/R**3]:
            if E<=x<=D:
                values.append(cost(x,D**3/x))
        total+=comb(n,d)*max(values)
    upper=1+(10**8*total.numerator)//total.denominator
    assert total<Q(upper,10**8)<1
    print('Refined',n,N,'strict upper bound in hundred-millionths',upper)
for n,N in enumerate([3600,7700,16500,34500,75000],10):
    sharpen(n,N)
