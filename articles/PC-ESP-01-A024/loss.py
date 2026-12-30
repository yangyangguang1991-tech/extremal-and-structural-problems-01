"""Two lower bounds on each closed rectangle. Python 3.10+, standard library."""
from fractions import Fraction as F
from math import isqrt, factorial
from pathlib import Path
from functools import lru_cache

U = 10**15
P = 1000
T = 400

def check(b):
    if not b:
        raise ArithmeticError("invalid bound")

def log_lower(x):
    check(x > 1)
    v = (x-1)/(x+1)
    return (U*2*sum(v**k/k for k in range(1,82,2)))//1

def exponential(x, up=False):
    # Units of 1/U. The input is an exact nonnegative grid value.
    check(0 <= x <= 6*U)
    r = U
    offset = int(up)
    for j in range(40,0,-1):
        r = U + (x*r)//(U*j) + offset
    return r + 2*offset

@lru_cache(None)
def column(k):
    return (log_lower(F(2*k,T)), exponential(2*(k+1)*U//T, True))

@lru_cache(None)
def row(i):
    v, w = F(2*P,i+1)-1, F(2*P,i)-1
    m = min(v*(1-v), w*(1-w))
    return (v*U//1, m*U//1)

def bound(i,k):
    # p in [i/P,(i+1)/P], t in [k/T,(k+1)/T].
    x = i*k*U//(P*T)
    low = U - (U*U-1)//exponential(x)-1
    log2t, upper = column(k)
    d, m = row(i)
    u = 42*m//100
    b = U+u+u*u//(2*U)
    b += b*m//(2*(k+1)*U//T+2*U-d)
    a = b*b*exponential(2*d*log2t//U)//(U*upper)
    check(0 < a < U)
    root = isqrt((U-a)*U)+1
    h = U*(U-root)//(U+root)
    first = U+i*h//P+i*(i-P)*h*h//(2*P*P*(U+h))
    r = (i-P)*a//P
    second = U+i*r*(4*P*U-(2*P-i)*r)//(8*P*P*U)
    return low*max(first,second)//(U*10**6)

def costs():
    home = Path(__file__).resolve().parent
    old = (home/'band.txt').read_text('ascii').splitlines()
    new = (home/'loss-trials.txt').read_text('ascii').splitlines()
    out = {F(r.split()[1]):int(r.split()[2]) for r in old
           if F(r.split()[1]) in (F('1.10'), F('1.963'))}
    for r in new:
        p, family, v = r.split()
        out[F(p)] = min(out.get(F(p),10**9),int(v))
    return sorted((int(p*P),v) for p,v in out.items() if (p*P)%1==0)

def verify(start=753):
    check(U%(P*T)==0 and U%T==0)
    check(F(8*log_lower(F(2))+log_lower(F(257,256)),U)
          - sum(F(1,j+1) for j in range(1,257)) > F(42,100))
    table = costs()
    check(len(table)==30)
    check(2*F(314159,100000)*F(300,1000)>=F(start,T))
    check(2*F(22,7)*F(2,5)<=F(1006,T))
    check(F(6)**41/factorial(41)<F(1,U))
    a = 1060
    total = 0
    for hi,c in table:
        if hi<=a:
            continue
        check(hi <= 1963)
        worst = min((bound(i,k),i,k) for i in range(a,hi)
                    for k in range(start,1006))
        print(a,hi,c,*worst,worst[0]-c,flush=True)
        check(worst[0]>c)
        total += (hi-a)*(1006-start)
        a = hi
    check(a==1963)
    print("Rectangles",total)

if __name__=="__main__":
    verify()
