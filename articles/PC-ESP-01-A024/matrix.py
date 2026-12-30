"""Two lower estimates on 30 real-cost rows. Python 3.11 and python-flint 0.9.0."""
from pathlib import Path
from functools import lru_cache
from flint import arb, ctx

ctx.prec = 112
HEIGHTS = [[1060,1100,274],[1100,1150,272],[1150,1200,268],[1200,1325,254],[1325,1400,258],[1400,1450,251],[1450,1500,248],[1500,1600,246],[1600,1700,240],[1700,1850,228],[1850,1900,225],[1900,1950,215],[1950,1960,193],[1960,1963,182]]
UNIT = 1000*2**16
ONE = arb(1)

def require(ok):
    if not ok:
        raise ArithmeticError("unresolved enclosure")

@lru_cache(None)
def exponents(i, j):
    p, h = arb(i)/UNIT, arb(j)/UNIT
    lo, hi = 2/h-1, 2/p-1
    m = (lo*(1-lo)).min(hi*(1-hi))
    v = (m*(422+97*(1-hi))/1000).exp()
    q = p/(p-1)
    return p, q/2, lo, hi, v, m

@lru_cache(None)
def axis(k):
    t = 2*arb.pi()*k/UNIT
    return t, (-t).exp()

def deficit(left, right, bottom, top, upper):
    p, u, d, D, gain, m = exponents(left, right)
    t = axis(bottom)[0]
    T, tail = axis(top)
    require(t > 1 and D < 1 and d > 0)
    a = tail*(2*t)**d*gain*(1+m/(2*T+(1-d)*(2-d)/2))
    require(a > 0 and a < 1)
    if right <= 1500*(UNIT//1000):
        # Three moments. Every choice is made from point balls.
        h = tail*d*gain*(2*T+2-d)**(d-1)
        k = (2*(t-D)*a+(1-D)*h)/(1+D)
        r, s, c = arb(52)/1000, a*601/1000, p-1
        e = 2*s*c
        det = 1-s*s-c*c
        require(det > 0 and r*(T+1-d) < 2-D)
        value = (1+r*r*d/(2-d))*a+2*r*(1-r*(T+1-d)/(2-D))*h
        j = (1+r*r)*((1+r*r)*(1-e*a)-e*r*(k+h))
        require(j > 0)
        den = j.sqrt()+c-s*value
        require(den > 0 and e < 1)
        chord = ((1-e)**u*(1+a)+(1+e)**u*(1-a))/2
        cost = (c+det/den)**p/chord**(p-1)
    else:
        # A quadratic majorant using the second phase moment.
        require(left >= 1500*(UNIT//1000) and 2*D < 1 and u > 1 and u < 2)
        lo, hi = 2*d, 2*D
        m2 = hi*(1-lo)
        b = axis(bottom)[1]**2*(4*T)**hi*(m2*58/100).exp()*(1+m2/(4*t))
        s = a*(2-2/p-(2-p)*a/10)
        require(s > 0 and s < 1)
        f = 1+s*s
        z = 2*s/f
        K = (1-z)**u-1+u*z
        require(K > 0)
        majorant = f**u*(1-u*z*a+K*(1+b)/2)
        require(majorant > 0)
        cost = majorant**(1-p)
    require(cost > 0)
    return (1-(-p*t).exp())*cost-upper

def verify(lo, hi, height, integer_cost):
    scale = UNIT//1000
    stack = [(lo*scale, hi*scale, height*scale, 300*scale)]
    leaves, least = 0, 10**12
    price = arb(integer_cost)/10**9
    while stack:
        a,b,c,d = stack.pop()
        gap = deficit(a,b,c,d,price)
        if gap > ONE/10**9:
            lower = int((gap.lower()*10**12).floor().unique_fmpz())
            least = min(least,lower)
            leaves += 1
        elif b-a > 1 and (b-a > 4*(d-c) or d-c == 1):
            m = (a+b)//2
            stack.extend([(a,m,c,d),(m,b,c,d)])
        else:
            require(d-c > 1)
            m = (c+d)//2
            stack.extend([(a,b,c,m),(a,b,m,d)])
    print(lo,hi,height,integer_cost,leaves,least,flush=True)
    return leaves

def main():
    from loss import costs
    rows, first, total = costs(), 1060, 0
    require(len(rows)==30)
    for last, cost in rows:
        bounds = [h for a,b,h in HEIGHTS if a <= first < last <= b]
        require(len(bounds)==1)
        total += verify(first,last,bounds[0],cost)
        first = last
    require(first == 1963)
    print("Leaves",total)

if __name__=="__main__":
    main()
