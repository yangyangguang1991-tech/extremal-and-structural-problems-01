"""Count accepted words by Hamming weight. Compare polynomials in p exactly."""
from math import comb

def actual(n):
    d=2*n+1
    freq=[0]*(d+1)
    for word in range(1<<d):
        a=word
        for _ in range(n):
            b,c=a>>1,a>>2
            a=(a&c)|(b&~a&~c)
        if a&1:
            freq[word.bit_count()]+=1
    return [sum(freq[j]*comb(d-j,k-j)*(-1)**(k-j) for j in range(k+1))
            for k in range(d+1)]

def formula(n):
    c=[0]*(2*n+2)
    c[n+1]+=1
    for i in range(1,n+1):
        h=2**i.bit_count()
        t=[1]+[comb(h,j)*(-2)**j//2 for j in range(1,h+1)]
        t+=[0]*(i+2-len(t))
        t[i+1]-=1
        for j,a in enumerate(t):
            for l,b in enumerate([1] if i==n else [1,-2,1]):
                c[i+j+l]+=a*b
    return c
total=0
for n in range(1,10):
    if actual(n)!=formula(n): raise ValueError(n)
    total+=1<<(2*n+1)
print(total,sum(2*n+2 for n in range(1,10)))
