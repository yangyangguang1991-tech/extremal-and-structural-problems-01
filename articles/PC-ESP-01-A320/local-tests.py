"""Independent enclosures using python-flint 0.9.0 and integer mass deficits."""
from flint import arb, ctx
from fractions import Fraction as Rat
from functools import lru_cache
from math import factorial
ctx.prec = 240
Y = 10**36

def scale(q):
    return arb(q.numerator)/q.denominator

@lru_cache(None)
def middle(p):
    x = arb(p)-arb(1)/3
    half = arb(1)/2
    for _ in range(8):
        x = (x+(x.gamma_upper(p,regularized=True)-half)/
             ((-x).exp()*x**(p-1)/arb(p).gamma())).mid()
    e = arb('1e-46')
    assert (x-e).gamma_upper(p,regularized=True)>half
    assert (x+e).gamma_upper(p,regularized=True)<half
    return x+arb(0,e)

def signs(p,y,nmax):
    # The Poisson recurrence is evaluated in ball arithmetic from the zero count.
    a = (-y).exp()
    cdf = arb(0)
    result = []
    for k in range(1,p+nmax+1):
        cdf += a
        if k>=p:
            t = (2*cdf-1)*Y
            v = min(Y,max(-Y,int(t.mid().floor().unique_fmpz())))
            assert abs(t-v)<2
            result.append(v)
        a = a*y/k
    return result

def check_chain(d,r,t,gain):
    p = d//2
    a,b = r/(1-r), t/(1-t)
    u = a/(a+b)
    i,j = u.numerator,u.denominator
    rate = 1+scale(a+b)
    med = middle(p)
    w = rate**(-p)
    weights = []
    mass = 0
    for n in range(10000):
        k = max(0,int((w*Y).mid().floor().unique_fmpz())-1)
        assert w*Y>=k
        weights.append(k)
        mass += k
        if Y-mass<10**10:
            break
        w *= (p+n)*(rate-1)/((n+1)*rate)
    else:
        raise AssertionError("Insufficient count range")
    left = signs(p,med/(1-scale(r)),n)
    right = left if r==t else signs(p,med/(1-scale(t)),n)
    center = signs(p,med*rate,n)
    # Direct conditional product for the joint gain. No pair subtraction.
    m = Y if gain else 0
    left = [v+m for v in left]
    right = [v+m for v in right]
    law = [Y]
    total = covered = 0
    for n,w in enumerate(weights):
        if w:
            accum = sum(q*left[k]*right[n-k] for k,q in enumerate(law) if q)
            total += w*(center[n]+m)*accum
            covered += w*sum(law)
        law = [((j-i)*v+i*u)//j for v,u in zip(law+[0],[0]+law)]
    # Every retained weight is rounded down. The missing mass absorbs both tails
    # and all binomial truncations. A product of three signed factors has error
    # at most 6/Y on the unit cube by telescoping.
    error = 1-arb(covered)/Y**2 + arb(6)/Y
    assert error>0 and error<arb('1e-24')
    joint = arb(total)/(Y**5*(8 if gain else 4))+arb(0,error)
    pi = arb.pi()
    R,T = scale(r),scale(t)
    if gain:
        assert abs(25*pi/(9*R**2)-d)<1 and R.is_finite() and r==t
        value = joint-arb(1)/8-(2*R.asin()+(R*T).asin())/(4*pi)
        return value*10**15, 10**11*pi**2*value/R**3
    main = 8/(3*arb(2*d).sqrt()*(2*pi)**arb('1.5'))*R*T/(1+R*T)
    main *= ((1-R)*(1-T)/((1+R)*(1+T))).sqrt()
    return joint*10**13,joint*10**9/main

for row in [["2","1/4","1/4","26954251175","902102752"],
            ["2","1/5","1/2","35729571363","984822164"],
            ["2","1/2","1/2","69892335159","1238374144"],
            ["8","1/4","1/4","14932057305","999489832"],
            ["8","1/5","1/2","18543085977","1022214449"],
            ["8","1/2","1/2","30415956290","1077838757"],
            ["32","1/4","1/4","7483528215","1001832528"],
            ["32","1/5","1/2","9136032381","1007274012"],
            ["32","1/2","1/2","14382402971","1019327565"],
            ["128","1/4","1/4","3737075569","1000577203"],
            ["128","1/5","1/2","4543709720","1001914295"],
            ["128","1/2","1/2","7088746516","1004804933"],
            ["512","1/4","1/4","1867743017","1000151616"],
            ["512","1/5","1/2","2268612353","1000484312"],
            ["512","1/2","1/2","3531654711","1001199314"],
            ["2048","1/4","1/4","933765757","1000038359"],
            ["2048","1/5","1/2","1133894759","1000121432"],
            ["2048","1/2","1/2","1764240703","1000299705"]]:
    d,r,t,l,m0 = row
    a1,a2 = check_chain(int(d),Rat(r),Rat(t),False)
    assert int(l)<a1<int(l)+1 and int(m0)<a2<int(m0)+1,(a1,a2)
    print('Verified',*row)
