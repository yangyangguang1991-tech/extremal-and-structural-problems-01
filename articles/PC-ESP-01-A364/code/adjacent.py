"""Rational outer estimates on the two conjugates and the missing successors."""
from fractions import Fraction as Q
from math import isqrt

def check(condition):
    if not condition:
        raise ArithmeticError("failed upper bound")

scale = 10**12

def sqrt_up(x):
    return Q(1+isqrt(x.numerator*scale**2//x.denominator),scale)

def cap(v):
    return (v.numerator*scale + v.denominator-1)//v.denominator

def harm(n):
    return Q(sum((scale+i-1)//i for i in range(1,n+1)),scale)

mu=Q(27,100)
for d in (5,7,9):
    check(Q(2,3*d) < mu*(1-Q(d,512))/2)
check(Q(2,33)<mu/4)
bands=[(4096,6,128),(8192,8,1449),(2**20,10,5793),(2**24,17,None)]
for (q,f,n),(upper,_,_) in zip(bands,bands[1:]):
    check(n*n>=2*upper and harm(n)<f)

def kept(alpha,price,coefficient,drop):
    if not alpha:
        return coefficient * (Q(3,4) if drop else 1)
    return sum(max(0,coefficient/r-price*r*alpha)
               for j in range(1,12) if (r:=2**j)!=drop)

for q,f,_ in bands:
    worst=[0,0,0]
    for k in range(512,1025):
        low=Q(1,k+1) if k<1024 else 0
        high=Q(1,k)
        a=mu+kept(low,mu,Q(1,2),0)
        a+=2*(f+Q(25,8)/mu)/(k-2/mu)
        a+=4*(f+Q(214,100)/(3*mu/4))/(3*(k-8/(3*mu)))
        err0=Q(19,5)*sqrt_up(Q(2,q))
        err1=Q(19,5)*sqrt_up((1+3*high)/q)
        extra=Q(2,9)-mu*(1-3*high)/2
        worst[0]=max(worst[0],a+err0,a+extra+err1)
        for j,price in [(1,Q(21,100)),(2,Q(13,100))]:
            if j==2 and k<736:
                continue
            v=price*((1+high)/2 if j==1 else 1)
            v+=kept(low,price,Q(1),4)
            v+=2*(f+5/price)/(k-2/price)
            v+=Q(5,4)*sqrt_up(Q(2,q))+(Q(4,q) if j==1 else 0)
            worst[j]=max(worst[j],v)
    check(max(worst)<1)
    print(q, f, *[cap(v) for v in worst])
print("Scale",scale)
