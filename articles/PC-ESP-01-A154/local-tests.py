"""Independent arithmetic for the accompanying proof. Standard Python 3.10+."""
from fractions import Fraction as F
from math import comb, gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions.")


def jets(polynomial, t, limit, p=None):
    h = t**3-t
    a = F(3*t*t-2,2*h)
    b = F(-3*t**4+3*t*t-4,2*h*h)
    values = []
    for r in range(limit):
        for s in range((limit-1-r)//2+1):
            # Coefficient of u^r w^s in P(t+u, a+b u+w).
            v = F(0)
            for (i,j),c in polynomial.items():
                if s > j:
                    continue
                for m in range(max(0,r-i),min(r,j-s)+1):
                    v += c*comb(i,r-m)*t**(i-r+m)*comb(j,s)*comb(j-s,m)*a**(j-s-m)*b**m
            if p is None:
                assert v == 0
            else:
                assert v.numerator % p == 0 and v.denominator % p
            values.append(v)
    return len(values)


def interpolation():
    first = {(0,0):44100,(0,2):864,(1,1):-50280,(2,0):-25,(2,2):14112}
    assert sum(jets(first,t,2) for t in (-3,-2,2,3)) == 8
    a = -4*44100*864
    b = 50280**2-4*(44100*14112-25*864)
    c = 4*25*14112
    assert (a,b,c,b*b-4*a*c) == (-152409600,38808000,1411200,2366382574080000)
    for num, primes in [(abs(a*c),[2,3,5,7]),(b*b-4*a*c,[2,3,5,7,97])]:
        for p in primes:
            while num % p == 0:
                num //= p
        assert num == 1
    cases = [(p,d) for p in range(11,85) if all(p%q for q in range(2,isqrt(p)+1))
             for d in range(1,18) if p<5*d and 7*p>=34*d-6 and d<=4*gcd(d,5*d+1-p)]
    assert cases == [(19,4),(29,6),(43,9)]
    coefficients = [
        [1,3,8,3,4,17,12,16,10,16,11,4,4,6,9,10,18,1],
        [0,4,4,22,21,16,18,2,2,0,7,24,10,15,8,8,1,1],
        [35,3,1,11,31,25,20,6,3,2,19,34,9,36,26,32,20,1]]
    terms = [(i,j) for i in range(7) for j in range(5) if (i+j)%2==0]
    for (p,d),line,lead in zip(cases,coefficients,[10,8,32]):
        pol = dict(zip(terms,line))
        assert len(pol) == len(terms) == len(line) == 18 and pol[6,0] == lead
        assert sum(jets(pol,t,M,p) for t,M in [(2,6),(-2,6),(3,3),(-3,3),(4,1),(-4,1)]) == 34
    print("W154. Eight rational contacts and 102 modular conditions verified.",cases)


if __name__=="__main__":
    interpolation()
