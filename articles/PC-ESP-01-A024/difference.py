"""Dyadic upper bounds for the simultaneous central difference estimate."""
from math import isqrt
from fractions import Fraction as Q
from functools import lru_cache
ROWS=[[61,320,0,12,330,300,9400,8],[320,640,1,12,480,240,9500,12],[640,768,1,9,420,170,9600,10],[768,864,2,6,420,90,9800,8],[864,928,2,4,360,60,9850,4],[928,960,2,3,310,45,9900,3],[960,987,2,2,255,30,9945,1]]
PARAMETERS=[(3,Q(1,2),Q(5,8),Q(1,24)),
            (3,Q(3,4),Q(13,16),Q(1,48)),
            (2,Q(4,5),Q(4,5),Q(1,20))]
N=2**58

def grid(z):
    return (z.numerator*N+z.denominator-1)//z.denominator

@lru_cache(None)
def roots(z):
    a=grid(z)
    pieces=[a]
    for k in range(10):
        a=isqrt(N*a)
        if a*a<pieces[-1]*N:a+=1
        pieces.append(a)
    return pieces

def upper(z,n):
    assert z>=0 and 1024<n<2048
    b=N
    for j,a in enumerate(roots(z)):
        if n & (1024>>j):
            b=(a*b+N-1)//N
    return Q(b,N)

def certificate(kind,n):
    k,l,a,b=PARAMETERS[kind]
    m1,m2=2*l/a,2*(1-l)/(k*b)
    P=Q(n,1024)
    def energy(z):
        return (upper(1+z,n)+upper(abs(1-z),n)-2)/(2*P)
    def val(s):
        return (a*energy(m1*s)+b*energy(m2*s))/(s*s)
    top=(a*m1**2+b*m2**2)*energy(Q(1))
    assert max(m1,m2)<=8
    tail=(a*upper(4*m1,n)+b*upper(4*m2,n))/(16*P)
    # Five dyadic intervals between 1/8 and 4.
    count=64
    middle=max(val(Q(j*2**r,8*count)) for r in range(5) for j in range(count,2*count+1))
    return max(top,tail,(1+Q(1,4*count*(count+1)))*middle)

def check(i,j,kind,y,t,b,d):
    k,l,a1,a2=PARAMETERS[kind]
    Y=Q(y,1000)
    T,B,D=Q(t,10000),Q(b,10000),Q(d,10000)
    p,P=1+Q(i,1024),1+Q(j,1024)
    C=certificate(kind,1024+j)
    H=Q(329,100)-Q(51,50)*(2-P)
    J=C*(1+B)
    E=Q(518,100)*(l+(1-l)*k*k)*T**2+6*Y**2
    assert a1+k*k*a2==1 and k*T<=1 and 0<D<1 and Y<=Q(12,1000)
    absorb=D*(1-D)-Y**2*J*(a1+a2)/(2*T*T)
    end=p*Q(328986,100000)-H-(J*H/2+(1+1/B)*E**2)/D
    end-=Y**2*(33+(5+Q(247,100)*J/D)**2/(D*(p-1)))
    assert absorb>0 and end>0,(i,j,float(C),float(absorb),float(end))
    return absorb,end,C

def main():
    last=61
    total=0
    for lo,hi,k,y,t,b,d,step in ROWS:
        assert lo==last and hi>lo
        last=hi
        vals=[check(i,min(i+step,hi),k,y,t,b,d) for i in range(lo,hi,step)]
        total+=len(vals)
        print(lo,hi,y,len(vals),*(int(min(row[c]for row in vals)*10**9)for c in (0,1)),flush=True)
    assert last==987
    print("Cells",total)

if __name__=="__main__":
    if not __debug__:raise SystemExit("Assertions must be enabled")
    main()
