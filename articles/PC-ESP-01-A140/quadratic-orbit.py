"""Check the normalized rational-root obstruction for an equality case in order five."""
from fractions import Fraction as Q
from math import gcd, isqrt

def discr(a,b):
    # b^6 times the discriminant at a/b of the quadratic in the cubic product.
    z=a**3+a*a*b+4*a*b*b+3*b**3
    return z*z-4*(a+b)*(3*a*a+3*a*b+b*b)*a*b*b

def square(t):
    return t>=0 and isqrt(t.numerator)**2==t.numerator and isqrt(t.denominator)**2==t.denominator

def products(x):
    # At x=-1 the leading coefficient vanishes.
    B=x**3+x*x+4*x+3
    C=x*(3*x*x+3*x+1)
    if x==-1:
        return {C/B}
    a,b=x.numerator,x.denominator
    v=isqrt(discr(a,b))
    return {(B+Q(k*v,b**3))/(2*(x+1)) for k in (1,-1)}

def sieve(H):
    m=8*3*5
    sq={j*j % m for j in range(m)}
    residues=[[j for j in range(m) if discr(j,i)%m in sq] for i in range(m)]
    for b in range(1,H+1):
        for j in residues[b%m]:
            for a in range(-H+(j+H)%m,H+1,m):
                if a==0 or gcd(a,b)!=1:
                    continue
                z=discr(a,b)
                if z>=0 and isqrt(z)**2==z:
                    yield Q(a,b)

def main():
    H=2048
    xs=sorted(sieve(H))
    if xs!=[Q(-2),Q(-1),Q(1,2),Q(1)]:
        raise ArithmeticError(xs)
    print("Maximum height",H)
    kept=[]
    for x in xs:
        for k in sorted(products(x)):
            if k==3 or k==0:
                continue
            P=(k-1)/(k-3)
            m=P-k
            if x**3+x*x+m*x-k or (P+m-1)*(1-P)+2*(P*m+k):
                raise ArithmeticError("elimination")
            disc=1-4*P
            other=(x+1)**2-4*k/x
            print("Root",x,"product",k,"quadratic discriminant",disc,"residual discriminant",other)
            if disc>0 and not square(disc) and other>0 and square(other):
                kept.append((x,k))
    if kept:
        raise ArithmeticError(kept)
    print("No admissible normalized root through height",H)

if __name__=='__main__':
    main()
