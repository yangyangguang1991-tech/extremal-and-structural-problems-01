"""Separated real and imaginary deficits. Integer bounds with exact fractions."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache

bands=[[61,100,4,0,200,300,30],[100,160,5,0,155,300,36],[160,256,6,0,125,300,40],[256,400,6,0,100,300,45],[400,512,6,0,85,330,45],[512,640,5,1,120,280,36],[640,768,4,1,100,250,33],[768,864,3,2,118,140,28],[864,928,2,2,116,80,26],[928,960,2,2,110,50,21],[960,987,1,2,105,25,17]]
cases=[(3,F(5,8),F(1,24),F(8,5),F(8),5),
       (3,F(13,16),F(1,48),F(24,13),F(8),3),
       (2,F(4,5),F(1,20),F(2),F(4),F(8,5))]
N=1<<64

@lru_cache(None)
def factors(x,up):
    v=(x.numerator*N+up*(x.denominator-1))//x.denominator
    out=[v]
    for _ in range(11):
        t=isqrt(v*N)
        v=t+int(up and t*t<v*N)
        out.append(v)
    return out

def power(x,n,up):
    # x raised to n/2048.
    assert 0<=x and 0<n<4096
    v=N
    for i,t in enumerate(factors(x,up)):
        if n&(2048>>i):
            v=(v*t+up*(N-1))//N
    return v

def scalar(P,a,b,m,n):
    assert 1<=min(m,n) and max(m,n)<=16
    def gain(x):
        return power(1+x,2*P,1)+power(abs(1-x),2*P,1)-2*N
    def den(x):
        u=power(1+x*x,P,0)-N
        assert u>0
        return u
    def quotient(x):
        return (a*gain(m*x)+b*gain(n*x))/(2*den(x))
    mid=max(quotient(F(i<<j,16*64)) for j in range(7) for i in range(64,129))
    tail=(a*(power(1+64*m*m,P,1)-N)+b*(power(1+64*n*n,P,1)-N))/den(F(8))
    return max(mid*(1+F(1,4*64*65)),tail)

def check(i,j,case,uu,zz,yy):
    k,a,b,v,w,moment=cases[case]
    assert a+k*k*b==1 and a*v+b*k*w==2 and a*v+b*k**3*w==2*moment
    u,z,Y=F(uu,100),F(zz,10000),F(yy,1000)
    p,P=1+F(i,1024),1+F(j,1024)
    C=scalar(1024+j,a,b,u*v,u*w)
    assert C>a+b and 0<z<1
    L=C/(2*u*(1-z))
    d=1-(a+b)/(2*u*L)
    assert d>0 and k*L*Y<1 and Y<=F(45,1000)
    H=F(328987,100000)-F(51,50)*(2-P)
    B,A,T=[F(t,100) for t in ((209,211,283) if i<864 else (165,167,223))]
    E=T*Y**2*(1+L**2*moment)
    gap=F(328986,100000)*p-H*(1+L/(2*u))
    gap-=Y**2*(F(168,100)+(A+B*L/(2*u))**2/(d*(p-1)))+E**2/z
    assert gap>0,(i,j,float(gap))
    return gap,d,1-k*L*Y

def main():
    prev=61
    total=0
    for lo,hi,step,case,u,z,y in bands:
        assert prev==lo<hi<=987 and not (lo<864<hi)
        prev=hi
        results=[check(i,min(i+step,hi),case,u,z,y) for i in range(lo,hi,step)]
        print(lo,hi,y,len(results),*[int(min(col)*10**9)for col in zip(*results)],flush=True)
        total+=len(results)
    assert prev==987
    print("Number of exponent cells",total)

if __name__=="__main__":
    if not __debug__:raise SystemExit("Run with assertions enabled")
    main()
