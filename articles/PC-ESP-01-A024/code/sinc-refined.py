"""Outward integer bounds for stronger four sinc integrals (1.97 and 4.45). Pure Python, assertions on."""
from fractions import Fraction as F
from math import factorial
import json
Q=10**21
N=1536
m=576
def up(a,b):
    assert b>0
    return -(-a//b)
def ceil_fixed(x):
    return up(x.numerator*Q,x.denominator)
def mul(a,b):
    assert a>=0 and b>=0
    return up(a*b,Q)
def sq(a):return mul(a,a)
def cbrt(x):
    assert x>=0
    if not x:return 0
    y=1<<((x.bit_length()+2)//3)
    while True:
        z=(2*y+x//(y*y))//3
        if z>=y:break
        y=z
    assert y**3<=x<(y+1)**3
    return y+1
def atan_sum(n,k):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(k))
lo=3141592653589793238462
hi=lo+1
assert F(lo,Q)<16*atan_sum(5,20)-4*atan_sum(239,7)
assert F(hi,Q)>16*atan_sum(5,21)-4*atan_sum(239,6)
# log of a ratio >=1 by argument reduction and the atanh series.
def unit_log(a,b):
    assert b<=a<=2*b
    v=up((a-b)*Q,a+b)
    term=v
    s=0
    for j in range(24):
        s+=up(2*term,2*j+1)
        term=mul(term,sq(v))
    return s+3*term
log2=unit_log(2,1)
def ln(a,b):
    assert a>=b>0
    k=a.bit_length()-b.bit_length()
    if b<<k>a:k-=1
    return k*log2+unit_log(a,b<<k)
def trig(i):
    if not i:return (0,0,Q,Q)
    if i==m:return (Q,Q,0,0)
    x=F(lo*i**3,Q*2*m**3)
    def pair(d):
        t=sum((-1)**k*x**(2*k+d)/factorial(2*k+d) for k in range(15))
        assert x**(30+d)*Q<factorial(30+d)
        return int(t*Q)-2,ceil_fixed(t)+2
    return (*pair(1),*pair(0))
t=[trig(i) for i in range(m+1)]
unit=[ln(Q,v[0]) if i else 3*ln(m,1)+2*Q for i,v in enumerate(t)]
logn=[ln(hi*i,Q) if i else None for i in range(N+1)]
assert logn[N]<=85*Q//10
den=2*m**3
# Each full cell is doubled for the negative real half-axis.
# The subdivision x=n+r^3/2 or n+1-r^3/2 removes the endpoint singularity.
tot=[0,0,0,0]
for n in range(N):
    for sign in (1,-1):
        for i in range(m):
            j=i+1
            sl,_,_,cu=t[i]
            slj,su,cl,_=t[j]
            assert slj>0
            left,right=(den*n+i**3,den*n+j**3) if sign==1 else (den*(n+1)-j**3,den*(n+1)-i**3)
            l=lo*left//den
            r=up(hi*right,den)
            if n==0 and sign==1:
                # sinc decreases, |sinc'| increases up to pi/2.
                kmin=slj*Q//r
                kmax=min(Q,up(t[i][1]*Q,l)) if i else Q
                L=ln(Q,kmin)
                J=up((kmax-cl)*Q,lo*right//den)+68*Q//10000
                V=169*Q//1000
            else:
                kmin=sl*Q//r
                kmax=min(Q,up(su*Q,l))
                assert kmin<=kmax
                # Direct logarithm for the first 8 periods, then use
                # log(pi*x)<=log(pi*n)+(x-n)/n.
                L=unit[i]+(ln(r,Q) if n<8 else logn[n]+up((right-den*n)*Q,den*n))
                c,d=(cl,cu) if sign==1 else (-cu,-cl)
                amin=min((c-kmax)*Q//l,(c-kmax)*Q//r)
                amax=max(up((d-kmin)*Q,l),up((d-kmin)*Q,r))
                J=max(-amin,amax)+min(68*Q//10000,up(54*Q**2,1000*l))
                vmin=kmin//2+min(amin*Q//l,amin*Q//r)
                vmax=up(kmax,2)+max(up(amax*Q,l),up(amax*Q,r))
                V=max(-vmin,vmax)+min(135*Q//100000,up(135*Q**2,10000*l))
            assert 0<=L<50*Q
            # U=(1.055-k^2)/(t^2+0.16), and k^1.97 <= kmax^2 exp(3*L/100).
            U=up((1055*Q**2//1000-kmin**2)*Q,l*l+16*Q**2//100)
            # Use exp(u) <= 1+u+3*u**2/4 for 0 <= u <= 1.
            assert 3*L<=100*Q
            ex=Q+up(3*L,100)+up(27*L*L,40000*Q)
            K=mul(sq(kmax),ex)
            ds=j**3-i**3
            tot[0]+=ds*mul(K,sq(L))
            tot[1]+=ds*mul(U,sq(L))
            tot[2]+=ds*sq(mul(V,445*Q//100+2*L))
            # sin(pi*r^3/2)/r^3 is decreasing. Cap the 3rd root upwards.
            ratio=up(r*j**3*Q,m**3*slj)
            tot[3]+=3*cbrt(up(J**8*ratio**2,Q**7))
first=[F(v,Q*m**3) for v in tot[:3]]+[F(tot[3],Q*m)]
# On n>=N use pi>3.14 and log(pi*N)<8.5.
b=F(85,10)
p=F(314,100)
def tail(a,c,d):
    v=a-1
    B=c+d*b
    # mean of (B+d*t)^2 over the cell with exponential density in t
    A=B*B+2*B*d+2*d*d
    return (A+2*d*(B+d)/v+2*d*d/v**2)/v
E=F(1,1-3*b/100)
base=2/(p*p*(N-1))
suf=[base*E*tail(F(197,100),0,1),base*F(1055,1000)*tail(F(2),0,1),
     base*F(514,1000)**2*tail(F(2),F(445,100),2),F(8,1)/(p*p*(N-1))]
assert 6**3*F(1055,1000)**8*F(N+1,N)**2<8**3
def show(obj):return [up(x.numerator*10**7,x.denominator) for x in obj]
out=[a+b for a,b in zip(first,suf)]
assert out[0]<F(1) and out[1]<F(27,10) and out[2]<F(13,2) and out[3]<F(4,5)
print(json.dumps(dict(power="1.97",offset="4.45",periods=N,steps=m,cells=2*N*m,scale=10**7,finite=show(first),
                      tails=show(suf),upper=show(out)),indent=2))
