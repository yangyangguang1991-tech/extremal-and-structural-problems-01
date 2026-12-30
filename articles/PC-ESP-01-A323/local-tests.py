"""Enumerate all signed row images at small moduli, without recursive lifting."""
from math import gcd,lcm
from collections import Counter
def check(b):
    if not b:raise ArithmeticError
def units(n):
    return [i for i in range(1,n)if gcd(n,i)==1]
tests=order4=0
for q in range(3,101):
    G=units(q)
    U=units(lcm(q,len(G)))
    samples=[(s,pow(s,-s,q))for s in U]
    for n in G:
        freq=Counter()
        bal=Counter()
        for s,x in samples:
            y=x*pow(n,s,q)%q
            check(y==pow(n*pow(s,-1,q),s,q))
            freq[y]+=1
            if q%2 and n*n%q==q-1:
                check(y==x*n%q or y==(-x*n)%q)
                bal[x]+=1 if y==x*n%q else -1
                order4+=1
            tests+=1
        check(set(freq)==set(G) and len(set(freq.values()))==1)
        check(not any(bal.values()))
print("Moduli",98,"image tests",tests,"order-four images",order4)
