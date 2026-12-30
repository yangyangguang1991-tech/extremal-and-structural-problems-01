"""Exact fixed-index profiles for 2**n - 2**j and a Fibonacci prime check."""
from fractions import Fraction
from math import gcd, isqrt
import json

def test(x):
    if not x:
        raise ArithmeticError("inconsistent counts")

def weight(j):
    seen={}
    initial=1%j
    a=initial
    while a not in seen:
        seen[a]=len(seen)
        a=a*2%j
    s=seen[a]
    m=len(seen)-s
    U=[z for z in range(1,m+1) if gcd(m,z)==1]
    good=[z for z in U if pow(2,j*(z+s*m),j)==pow(2,j,j)]
    test(s<=j and 1 in good)
    # 2-adic part is already zero on both sides. On the odd part
    # the condition is a single unit class modulo ord(2)/gcd(ord(2),j).
    d=m//gcd(m,j)
    test(good==[z for z in U if (z-1)%d==0])
    return Fraction(len(good),j*len(U))

def fib(n,m):
    if not n:
        return 0,1%m
    a,b=fib(n//2,m)
    u,v=a*(2*b-a)%m,(a*a+b*b)%m
    return (v,(u+v)%m) if n%2 else (u,v)

def run():
    w=[weight(j) for j in range(1,101)]
    test(w[:2]==[1,Fraction(1,2)])
    print(json.dumps([str(b) for b in w[:20]]))
    print("profiles",len(w),"sum",sum(w))
    primes=[p for p in range(7,10000) if all(p%q for q in range(2,1+isqrt(p)))]
    hit=[p for p in primes if fib(p+1,p)[0]==0]
    test(hit==[p for p in primes if p%5 in (2,3)])
    print("Fibonacci",len(primes),len(hit))

if __name__=="__main__":
    run()
