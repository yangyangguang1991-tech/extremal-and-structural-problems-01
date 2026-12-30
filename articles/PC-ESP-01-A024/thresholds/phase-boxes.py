"""Fourteen strengthened height thresholds. Python 3.11 with python-flint 0.9.0."""
from flint import arb as R, ctx
from functools import lru_cache
ctx.prec=136
prices=[
    (1060, 1100, 273, 933322919),
    (1100, 1150, 270, 937968840),
    (1150, 1200, 266, 942901364),
    (1200, 1225, 251, 943173481),
    (1225, 1250, 251, 945336502),
    (1250, 1275, 251, 947541686),
    (1275, 1300, 251, 949762212),
    (1300, 1325, 251, 952003064),
    (1325, 1350, 255, 955919525),
    (1350, 1375, 255, 957112547),
    (1375, 1400, 255, 958397208),
    (1400, 1425, 248, 959762608),
    (1425, 1450, 248, 961185837),
    (1450, 1475, 245, 962670849),
    (1475, 1500, 245, 964202815),
    (1500, 1525, 242, 965778660),
    (1525, 1550, 242, 967396546),
    (1550, 1575, 242, 969044873),
    (1575, 1600, 242, 970725623),
    (1600, 1625, 235, 975599905),
    (1625, 1650, 235, 976828003),
    (1650, 1700, 235, 979524618),
    (1700, 1750, 221, 982497753),
    (1750, 1800, 221, 985701691),
    (1800, 1850, 221, 989099031),
    (1850, 1900, 217, 992658221),
    (1900, 1925, 208, 994490268),
    (1925, 1950, 208, 996353820),
    (1950, 1960, 185, 997106398),
    (1960, 1963, 174, 997472399),
]
def ensure(b):
    if not b:raise ArithmeticError("failed enclosure")
def minimum(a,b):return a.min(b)
def maximum(a,b):return -minimum(-a,-b)
pi=R.pi()
unit=1000*(1<<19)
@lru_cache(maxsize=20000)
def height(k):return 2*pi*k/unit
@lru_cache(maxsize=20000)
def exponent(i,j):
    P=R(i)/unit
    d=R(2*unit)/j-1
    D=2/P-1
    ensure(0<d and D<1)
    G=1/maximum((1+d).gamma(),(1+D).gamma())
    m=minimum(d*(1-d),D*(1-D))
    power=P/(2*P-2)
    upper=0
    if 2*i>=3*unit:
        ensure(2*D<1 and power>1 and power<2)
        upper=((D-d)**2).exp()/minimum((1+2*d).gamma(),(1+2*D).gamma())
    return P,d,D,G,m,power,upper

def compare(i,j,k,l):
    P,d,D,G,m,Q,upper=exponent(i,j)
    t,T=height(k),height(l)
    ensure(t>1)
    factor=1-(-P*t).exp()
    w=(-T).exp()*G
    a=w*(2*t)**d*(1+m/(2*T+(1-d)*(2-d)/2))
    ensure(a>0 and a<1)
    if 2*j<=3*unit:
        z=R(1)/20
        c=P-1
        s=3*a/5
        det=1-s*s-c*c
        b=2*c*s
        ensure(det>0 and b<1)
        h=w*d/(2*T+2-d)**(1-d)
        second=(2*(t-D)*a+(1-D)*h)/(1+D)
        coeff=1-z*(T+1-d)/(2-D)
        ensure(coeff>0)
        H=a*(1+z*z*d/(2-d))+2*z*coeff*h
        A=1+z*z
        J2=A*(A-b*(A*a+z*(h+second)))
        ensure(J2>0)
        denom=J2.sqrt()+c-s*H
        ensure(denom>0)
        V=((1+a)*(1-b)**Q+(1-a)*(1+b)**Q)/2
        return factor*(c+det/denom)**P/V**(P-1)
    ensure(2*i>=3*unit)
    U=(-2*t).exp()*(4*T)**(2*D)*upper*(1+D*(1-2*d)/(2*t))
    s=a*(1/Q-(2-P)*a/10)
    ensure(s>0 and s<1)
    F=1+s*s
    first=F**Q
    linear=first*Q*2*s/F
    rem=(1-s)**(2*Q)+linear-first
    ensure(rem>0)
    cost=first-linear*a+rem*(1+U)/2
    ensure(cost>0)
    return factor/cost**(P-1)
def prove(a,b,start,price):
    q=unit//1000
    target=R(price)/10**9
    queue=[(a*q,b*q,start*q,1100*q)]
    leaves=0
    size=0
    worst=10**12
    while queue:
        i,j,k,l=queue.pop()
        gap=compare(i,j,k,l)-target
        if gap>R(1)/10**8:
            leaves+=1
            size+=(j-i)*(l-k)
            worst=min(worst,int((gap.lower()*10**12).floor().unique_fmpz()))
        elif j-i>1 and (j-i>3*(l-k) or l-k==1):
            u=(i+j)//2
            queue.extend([(u,j,k,l),(i,u,k,l)])
        else:
            ensure(l-k>1)
            u=(k+l)//2
            queue.extend([(i,j,u,l),(i,j,k,u)])
    ensure(size==(b-a)*(1100-start)*q**2)
    ensure(1-(-R(a)*height(1100*q)/1000).exp()>target+R(1)/10**8)
    print(a,b,start,price,leaves,worst,flush=True)
    return leaves
if __name__=="__main__":
    last=1060
    count=0
    for a,b,start,c in prices:
        ensure(a==last and b>a)
        count+=prove(a,b,start,c)
        last=b
    ensure(last==1963 and len(prices)==30)
    print("Closed leaves",count)
