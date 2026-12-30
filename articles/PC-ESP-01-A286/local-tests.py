"""Independent integer tests for the shape threshold and the rank cutoff."""
from fractions import Fraction as Q
from math import comb, factorial
from itertools import product
from decimal import Decimal as D, getcontext

scale = 10**30

def log_low(a,b):
    # All arguments are at least one. Use log(v) = 2 atanh((v-1)/(v+1)).
    assert a >= b > 0
    j = 0
    while a>2*b:
        b *= 2
        j += 1
    num,den = a-b,a+b
    def term(n,d):
        t = n*scale//d
        s = 0
        for i in range(1,70,2):
            s += 2*t//i
            t = t*n*n//(d*d)
        return s
    return term(num,den) + j*term(1,3)

def shape(p,l):
    # p and l are the right and left endpoints in hundredths.
    # Bound psi(p+64) with the integral remainder from the median calculation.
    a = p+6400
    x = 2*l+125
    low = log_low(2*a,x) - (50*scale+a-1)//a - (10000*scale+12*a*a-1)//(12*a*a)
    low -= sum((100*scale+p+100*j-1)//(p+100*j) for j in range(2,64))
    lower = upper = scale
    total = 0
    for k in range(1,301):
        denom = 2*(p+100*k)
        lower = lower*x//denom
        upper = (upper*x+denom-1)//denom
        sign = k*low-scale
        total += (lower if sign>=0 else upper)*sign//scale
        low += 100*scale//(p+100*(k+1))
    # The omitted terms are positive from psi(p+k+1)>log(p+k+1/2).
    assert 2*(p+30100+50) > 2*x
    return total - scale//2

def shape_test():
    pts = list(range(101))+list(range(105,10001,5))
    vals = [shape(p,l) for l,p in zip(pts,pts[1:])]
    assert len(vals)==2080 and min(vals)>scale//10000
    print("Shape intervals",len(vals),"minimum lower bound in billionths",min(vals)//10**21)

def probability_test():
    # Decimal diagnostic only. Integrate the gamma density from zero.
    getcontext().prec = 58
    pi = D("3.141592653589793238462643383279502884197169399375105820975")
    gam = [D(1),pi.sqrt()/2]
    for k in range(2,201):
        gam.append(gam[k-2]*k/2)
    def score(k,x):
        p = D(k)/2
        t = x**(k//2)*(-x).exp()/gam[k]
        if k%2: t *= x.sqrt()
        v = s = D(1)
        j = 0
        while v>s*D("1e-49"):
            j += 1
            v *= x/(p+j)
            s += v
        return 1-t*s,p.sqrt()*t
    def upper(k,m):
        a,b = D(0),D(24)
        for _ in range(110):
            t = (a+b)/2
            if score(k,t)[0]>m:a=t
            else:b=t
        return score(k,(a+b)/2)[1]
    for k,lo in enumerate((17498466,23227445,26707109,29113082,30903445,
                          32302113,33433488,34372942,35169139,35855079),1):
        for j in (0,1):
            m = D(lo+j)/10**8
            assert (upper(k,m)-upper(k+1,m))*(1-2*j)>0
    print("Ten switch brackets, both endpoints, checked by decimal bisection.")

if __name__=="__main__":
    shape_test()
    x = Q(321,2)
    from itertools import accumulate
    sums = list(accumulate(x**j/factorial(j) for j in range(431)))
    b_upper = sums[159]/sums[-1]
    assert b_upper < Q(1,2) and 9 < 4*Q(3141,1000)*1100*(Q(1,2)-b_upper)**2
    print("Exact upper estimate at rank 320 gives a cutoff below 1100.")
    probability_test()
