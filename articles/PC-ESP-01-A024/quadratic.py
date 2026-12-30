"""Rational verification for the translated quadratic remainders.
Python 3.10 or later. Column 3 is the exponent step in units of 1/1024.
"""
from fractions import Fraction as F
from math import isqrt,factorial
from functools import lru_cache

bands=[[61,80,2,1,310,150,23,34],
       [80,110,2,1,300,150,24,38],
       [110,150,2,1,280,148,24,44],
       [150,200,4,1,250,140,25,51],
       [200,256,5,1,165,102,25,58],
       [256,320,5,1,155,103,26,66],
       [320,400,5,1,140,100,27,75],
       [400,512,5,1,122,98,28,80],
       [512,600,5,1,112,99,29,85],
       [600,700,4,1,103,99,30,87],
       [700,784,4,1,100,103,31,85],
       [784,864,3,1,100,110,32,76],
       [864,928,2,2,155,150,33,71],
       [928,960,1,3,225,208,33,68],
       [960,987,1,3,212,190,33,61]]
shapes={1:(3,F(5,8),F(1,24),F(5)),
        2:(3,F(13,16),F(1,48),F(13,3)),
        3:(2,F(4,5),F(1,20),F(2))}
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

def check(i,j,shape,mm,ll,tt,yy):
    m,L,beta=[F(t,100)for t in (mm,ll,tt)]
    k,a,b,v=shapes[shape]
    p,P=1+F(i,1024),1+F(j,1024)
    C=scalar(1024+j,a,b,m,m*v)
    assert C>a+b and k*L<=F(9,2)
    # Upper round m**(2-p), then take the reciprocal.
    def scale(x):return (p-1)*N/power(x,2048-2*i,1)
    rows=[(a/C,m,L,scale(m)),(b/C,v*m,k*L,scale(v*m))]
    d=1-(a+b)/C
    A=d*(p-1)+sum(r*f for r,u,l,f in rows)
    B=sum(r*f*u*u for r,u,l,f in rows)
    assert 1<F(64)*min(A,B) and A<=1 and sum(r*u*u for r,u,l,f in rows)<8
    assert 0<=beta<=F(1,2)
    w=F(987,100)*F(yy,1000)**2
    M=2/p
    assert w<=F(2,25)
    JMAX=15
    P0,Q,R,S,X,Y=[[]for _ in range(6)]
    for n in range(2*JMAX+1):
        cc=F((-1)**(n//2),factorial(n))
        hh=F(1,factorial(n))
        arr=[(cc*r*l**n*(u if n%2 else 1),f)for r,u,l,f in rows]
        t=sum(c*f for c,f in arr)+(0 if n else d*(p-1))
        r=hh-sum(c for c,f in arr)-(0 if n else d)
        if n%2:
            Q.append(t);S.append(r);Y.append(-beta*hh)
        else:
            P0.append(t);R.append(r);X.append(-beta*hh)
    assert P0[0]==A and R[0]==0
    du=[F(0)]*(JMAX+2)
    gap=[F(0)]*(JMAX+2)
    gap[:3]=p/6-beta,F(1,125)-beta*p/6,-beta/125
    def mul(f,g,i):return sum(f[m]*g[i-m] for m in range(i+1))
    for j0 in range(JMAX+1):
        def dot(f,g,a,b):return mul(f,g,j0)/A+mul(a,b,j0-1)/B
        J=(A if j0==0 else 0)-dot(P0,P0,Q,Q)
        I=dot(P0,R,Q,S)
        II=dot(P0,X,Q,Y)
        U=I-J/M
        V=I-J/(2*M)+(M/2)*dot(R,R,S,S)
        V1=II+M*dot(R,X,S,Y)
        V2=(M/2)*dot(X,X,Y,Y)
        den=2*j0+1
        if not j0:assert U==V==0
        else:
            gap[j0-1]-=V/den
            du[j0-1]+=j0*(U if j0==1 else min(0,U))
            du[j0]+=j0*(II if j0==1 else min(0,II))
        gap[j0]-=V1/den
        gap[j0+1]-=V2/den
    def bound(f):return f[0]+sum(min(0,x)*w**i for i,x in enumerate(f) if i)
    h=F(102,987)*(2-P)
    alpha=bound(du)
    margin=bound([a+h*b for a,b in zip(gap,du)])
    assert alpha>F(1,2) and margin>F(1,10000),(i,j,float(alpha),float(margin))
    return alpha,margin
def main():
    prev=61
    total=0
    assert 2*10**6*16*9**32*F(2,25)**15/factorial(32)<F(1,10**12)
    for lo,hi,step,*data in bands:
        assert prev==lo<hi<=987
        values=[check(i,min(i+step,hi),*data) for i in range(lo,hi,step)]
        print(lo,hi,data[-1],len(values),*[int(min(col)*10**9)for col in zip(*values)],flush=True)
        total+=len(values)
        prev=hi
    assert prev==987
    print("Cells",total)
if __name__=="__main__":
    if not __debug__:raise SystemExit("Run with assertions enabled")
    main()
