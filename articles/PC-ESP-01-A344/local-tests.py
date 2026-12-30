"""Small rational calculations for the reciprocal sine estimates."""
from fractions import Fraction as Q
from math import gcd
from itertools import product

def check(b):
    if not b:
        raise ArithmeticError("comparison failed")

def bounds():
    f=[0,1]
    for _ in range(31):
        f.append(f[-1]+f[-2])
    check(7+2*sum(Q(1,i) for i in range(1,31))<15)
    check(15*f[32]*4**31<7**31)
    check(Q(5,3)*(1+Q(2,7*31))<Q(7,4))
    val=Q(0)
    for r in (3,4,5):
        t=Q(10*r*r,121)
        val+=1/(r*(1-t/6+t*t/130))
    check(val<Q(197,200))
    print("Fibonacci anchor", f[32], "modulus eleven upper", val)

def cases():
    # Directly enumerate the possible complete orbits up to size 17
    # by inverting the divisor parameter and marking all representatives.
    cycles=0
    for n in range(3,18):
        eligible=set()
        for t in (2**n-1,2**n+1):
            for k in range(1,(t*4**n)//7**n+1):
                if t%k==0:
                    eligible.add(t//k)
        feasible=[]
        for q in sorted(eligible):
            seen=set()
            for x in range(1,(q+1)//2):
                if x in seen or gcd(x,q)>1:
                    continue
                a={min(y,q-y) for y in ((x<<i)%q for i in range(n))}
                seen.update(a)
                if len(a)!=n:
                    continue
                cycles+=1
                budget=q-sum(a)
                if budget>=0:
                    feasible.append(q)
                    choices={v for v in a if q-2*v<=budget}
                    check(choices=={max(a)})
                    check(budget==(1 if q==2**n-1 else 2))
        check(feasible==[2**n-1,2**n+1])
    check(cycles==15863)
    print("Unsigned cycles", cycles)


if __name__=='__main__':
    bounds()
    cases()
