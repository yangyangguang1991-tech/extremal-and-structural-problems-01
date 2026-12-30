"""Small rational calculations for the reciprocal sine estimates."""
from fractions import Fraction as Q
from math import gcd
from itertools import product

def check(b):
    if not b:
        raise ArithmeticError("comparison failed")

def exceptional():
    # Test all shifts of the other four sets at once after normalizing r_4.
    def bits(a,r):
        return sum(1<<((k*11//a+r)%11) for k in range(a))
    choices={a:[bits(a,r) for r in range(11)] for a in (1,3,5,9)}
    start=bits(4,0)
    hits=0
    for w,x,y,z in product(*(choices[a] for a in (1,3,5,9))):
        b=[start,w,x,y,z]
        if all(sum((m>>i)&1 for m in b)==2 for i in range(11)):
            hits+=1
    check(hits==0)
    check(28*Q(25,72)==Q(175,18)<Q(314,100)**2)
    print("Complete shift assignments",11**4,"solutions",hits)

def small():
    for d,n in [(7,3),(9,3),(15,4),(17,4),(31,5),(33,5)]:
        unseen={a for a in range(1,d//2+1) if gcd(a,d)==1}
        small=[]
        while unseen:
            x=min(unseen)
            orbit={min(a,d-a)for a in ((x<<j)%d for j in range(n))}
            check(len(orbit)==n and orbit<=unseen)
            unseen-=orbit
            if 1 not in orbit:
                v=sum(Q(3*d*d,r*(3*d*d-5*r*r)) for r in orbit)
                check(v<1)
                small.append(sorted(orbit))
        print("Modulus",d,"outside orbits",small)
if __name__=='__main__':
    small()
    exceptional()
