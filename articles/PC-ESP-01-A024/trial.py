"""Rational bounds for a real trial and two capped projection moments."""
from fractions import Fraction as F
from math import factorial, isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def atan_inv(n, count):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(count))

pl = 16*atan_inv(5,12)-4*atan_inv(239,5)
pu = 16*atan_inv(5,13)-4*atan_inv(239,4)
assert 3 < pl < pu < F(22,7)
S = 10**14

def ceil(v):
    return -(-v.numerator // v.denominator)

def up(v):
    return F(ceil(v*S), S)

def eighth(n):
    k = isqrt(isqrt(isqrt(n)))
    assert k**8 <= n < (k+1)**8
    return k

def bound(u,j):
    k = eighth((u.numerator**j*S**8)//(u.denominator**j))+1
    assert k**8*u.denominator**j > u.numerator**j*S**8
    return k

@lru_cache(None)
def trig(arg,sinc):
    assert 0 <= arg <= F(1,2)
    x = (pl*arg)**2
    return up(sum(F((-1)**k, factorial(2*k+int(sinc)))*x**k for k in range(9)))

beta = F(13,10)**2
def envelope(x):
    return 9*(x*x/beta-1)/((4*x*x-1)*(4*x*x-9))

def trial():
    n, m, stop = 8192, 512, 64
    js = (8,9,10)
    a,b = [0]*3,[0]*3
    for i in range(n):
        x,y = F(i,n), F(i+1,n)
        t = pu*trig(min(abs(x-F(1,2)),abs(y-F(1,2))),True)
        u = t*(1-x*x/beta)/(4*(x+F(1,2))*(1-4*x*x/9))
        x,y = 1+x,1+y
        v = 9*t*max(abs(1-x*x/beta),abs(1-y*y/beta))/(4*(4*x*x-1)*(x+F(3,2)))
        for k,j in enumerate(js):
            a[k] += bound(up(u),j)+bound(up(v),j)
    for i in range(2*m,stop*m):
        x = F(i,m)
        u = envelope(x)*trig(F(min(i%m,m-1-i%m),m),False)
        for k,j in enumerate(js):
            b[k] += bound(up(u),j)
    endpoints = []
    for k,j in enumerate(js):
        p = F(j,8)
        tail = F(2,1)/pl*F(bound(envelope(F(stop)),j),S)*(1+stop/(2*p-1))
        val = F(a[k],n*S)+F(b[k],m*S)+tail
        endpoints.append((p,val))
        print("trial", p, "integral upper in billionths", ceil(val*10**9))
    for (l,f),(h,g) in zip(endpoints,endpoints[1:]):
        slope = (g-f)/(h-l)
        assert slope < 0
        loc = max(l,min(h,(slope*l-f)/(2*slope)))
        val = loc*(f+(loc-l)*slope)
        print("interval", l,h,"ratio lower in millionths", 10**6//val)
        assert val*F(1037,1000) < 1

def projection():
    n,stop = 8192,16
    def w(i):
        return eighth((n**42*S**8)//(n*n+i*i)**21)
    den, first, second = 0,0,0
    left = w(0)
    for i in range(stop*n):
        right = w(i+1)
        den += left+1
        first += min(i,2*n)**2*right
        second += 2*n*max(0,i-2*n)*right
        left = right
    # Above stop the density is at most t^(-5).
    upper = F(den,n*S)+F(1,4*stop**4)
    for label,tot,need in [('square',first,389),('excess',second,18)]:
        val = F(tot,n**3*S)/upper
        print(label,"lower in millionths", val*10**6//1)
        assert val > F(need,1000)

if __name__ == "__main__":
    projection()
    trial()
