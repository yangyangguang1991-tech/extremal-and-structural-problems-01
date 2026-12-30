"""Alternative rational majorants for the integral bounds in A024.
Python 3, standard library only. The unit of fixed precision is 10^-24.
No stored program output is read. Multiple periods share one interval
enclosure in the distant part of the sum. Angles use a common grid.
"""
from math import factorial
from fractions import Fraction as F

def check(p, msg):
    if not p:
        raise ArithmeticError(msg)

def up(x,y):
    return -((-x)//y)

B=10**24
def q(u):
    v=F(u)*B
    check(v.denominator==1,u)
    return int(v)

def angle(k):
    f=sum(F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(32))
    return f,f+F(1,65*k**65)

a,b=angle(5)
c,d=angle(239)
pi=int((16*a-4*d)*B)
check(16*b-4*c<F(pi+1,B) and pi//10**8==31415926535897932,'pi')
def trig(t,odd):
    # Polynomial at the lower angle, then include the first omitted term.
    D=1
    X=B**2
    s=0
    for j in range(16):
        s+=(-1)**j*(B*D//(X**j*factorial(2*j+odd)))
        D*=t*t
    if odd:
        s=s*t//B
    # Absolute truncation is at most 1.58^32/32!, below one unit.
    # The 16 termwise errors, final multiplication and angle error
    # together take fewer than 40 units in both parities.
    return max(0,s-40),min(B,s+40)

def logpart(x):
    # x in [1,2]. Floor the atanh series throughout, then bound the tail.
    z=(x-B)*B//(x+B)
    zz=z*z//B
    val=z
    total=0
    for j in range(27):
        total+=2*val//(2*j+1)
        val=val*zz//B
    # The power error stays below 4 units by the 1/9 contraction.
    # 27 terms, each losing at most 9 units, and a tail below 1.
    return total,total+250
log2=logpart(2*B)
def logs(x):
    check(x>0,'log')
    n=x.bit_length()-B.bit_length()
    if n>=0:
        if x<B<<n:n-=1
    elif x<<(-n)<B:
        n-=1
    y=(x>>n if n>=0 else x<<(-n))
    check(B<=y<2*B,'reduction')
    l,h=logpart(y)
    return l+n*log2[n<0],h+1+n*log2[n>=0]

def cr(x):
    if x<=0:return 0
    v=1<<((x.bit_length()+2)//3)
    while True:
        r=(2*v+x//(v*v))//3
        if r>=v:break
        v=r
    check(v**3<=x<(v+1)**3,'cube root')
    return v+1

def expbound(z):
    # For 0 <= z <= 1, the series starting at z^5 is at most z^5/100.
    check(0<=z<=B,'exponential')
    c=up(B,100)
    for m in (24,6,2,1):
        c=up(B,m)+up(c*z,B)
    return B+up(c*z,B)

def grid(m):
    out=[]
    D=2*m**3
    for i in range(m+1):
        t=pi*i**3//D
        s0,s1=trig(t,1)
        c0,c1=trig(t,0)
        if not i:
            s0=s1=0
            c0=c1=B
        if i==m:
            c0=c1=0
            s0=s1=B
        out.append((i**3,t,s0,s1,c0,c1,logs(s0)[0] if i else None))
    return out

def integrate(start,end,g):
    # All integer periods n with start <= n < end are covered at once.
    m=len(g)-1
    D=m**3
    sums=[0]*11
    for side in (0,1):
        # Tangent to log(t) at the midpoint of the last period.
        v=(pi+1)*(2*end-1)//2
        w=logs(v)[1]
        for i in range(m):
            l,tl,s0,sl,c0,c1,ls=g[i]
            h,th,sh,s1,d0,d1,hs=g[i+1]
            if side:
                t0=pi*(2*D*(start+1)-h)//(2*D)
                t1=up((pi+1)*(2*D*end-l),2*D)
                lo,hi=-c1,-d0
            else:
                t0=pi*(2*D*start+l)//(2*D)
                t1=up((pi+1)*(2*D*(end-1)+h),2*D)
                lo,hi=d0,c1
            if start==side==0:
                # k is decreasing here. |k'| increases and -k'' decreases.
                kl=sh*B//t1
                kh=B if i==0 else min(B,up(sl*B,t0))
                L=-logs(kl)[0]
                Lj=L
                deriv=up((up(s1*B,th)-d0)*B,th)
                val=(B//6+1-t0*t0//(20*B)+up(t0**4,336*B**3)
                     -t0**6//(12960*B**5)+up(t0**8,887040*B**7))
            else:
                kl=s0*B//t1
                kh=min(B,up(s1*B,t0))
                lgt=logs(t1)[1] if end<=6 else w+up((t1-v)*B,v)
                if i:
                    L=Lj=lgt-ls
                else:
                    # For the first cell S>=r^3. The mean of (-log u)^2
                    # is 2, and for kh use the point at the other endpoint.
                    Lj=lgt+logs(D*B)[1]
                    L=Lj+2*B
                dl,dh=lo-kh,hi-kl
                deriv=up(max(abs(dl),abs(dh))*B,t0)
                # k/2+(cos-k)/t^2; keep the signs of both summands.
                low=kl//2+dl*B*B//((t0 if dl<0 else t1)**2)
                high=up(kh,2)+up(dh*B*B,(t1 if dh<0 else t0)**2)
                val=max(-low,high)
            check(0<=kl<=kh<=B and min(L,Lj)>=0,'range')
            J=deriv+min(qj,up(qt*B,max(1,t0)))
            V=val+min(qv,up(qw*B,max(1,t0)))
            U=up((qu*B-kl**2)*B,t0*t0+qa*B)
            f=up(kh**2*L**2,B**3)
            mass=h-l
            sums[0]+=mass*up(f*expbound(up(2*Lj,100)),B)
            sums[1]+=mass*up(f*expbound(up(3*Lj,100)),B)
            sums[2]+=mass*up(U*L**2,B**2)
            sums[3]+=mass*up(V**2*(qc+2*L)**2,B**3)
            sums[4]+=mass*up(V**2*(qd+2*L)**2,B**3)
            for ix,coefficient in enumerate((4,7)):
                unit=expbound(up(coefficient*Lj,400))
                gain=up(unit**4,B**3)
                sums[6+ix]+=mass*up(f*gain,B)
            sums[8]+=mass*f
            sums[9]+=mass*up(V**2*((26*B//10)+up(2036*L,1000))**2,B**3)
            sums[10]+=mass*up(V**2,B)
            # Integrate r^-2 against d(r^3) explicitly.
            rad=up(J**8*(t1*h)**2,(D*sh)**2*B**5)
            sums[5]+=3*m*m*cr(rad)
    return [up(x*(end-start),D) for x in sums]

qj,qt,qv,qw,qu,qa,qc,qd=map(q,('.0068','.054','.00135','.0135','1.055','.16','6.7','4.45'))
def tail(N,alpha,c,e,weight):
    # Index n is replaced by an integral beginning at N-1.
    z=F(logs((pi+1)*N)[1],B)
    p=F(pi,B)
    v=F(alpha)-1
    x=c+e*z
    h=x**2+2*e*x+2*e**2+2*e*(x+e)/v+2*e**2/v**2
    a=(2-F(alpha))*z*B
    factor=F(expbound(up(a.numerator,a.denominator)),B)
    return 2*weight*h*factor/(p**2*(N-1)*v)

check(F(158,100)**32*B<factorial(32),'trigonometric tail')
check(3*B<3**55,'logarithm tail')
N=4096
total=[0]*11
tables={m:grid(m) for m in (1536,768,256)}
n=steps=groups=0
while n<N:
    m=1536 if n<12 else (768 if n<72 else 256)
    right=min(N,n+max(1,n//100))
    inc=integrate(n,right,tables[m])
    total=[x+y for x,y in zip(total,inc)]
    n=right
    steps+=2*m
    groups+=1
print('Groups',groups,'intervals',steps,'cutoff',N)
check(6**3*F('1.055')**8*F(N+1,N)**2<8**3,'fourth tail coefficient')
tails=[tail(N,F('1.98'),0,1,1),tail(N,F('1.97'),0,1,1),tail(N,2,0,1,F('1.055')),
       tail(N,2,F('6.7'),2,F('.514')**2),tail(N,2,F('4.45'),2,F('.514')**2),
       F(8,1)/(F(pi,B)**2*(N-1))]
tails.extend([tail(N,F('1.96'),0,1,1),tail(N,F('1.93'),0,1,1),tail(N,F(2),0,1,1),tail(N,2,F('2.60'),F('2.036'),F('.514')**2),tail(N,2,F(1),F(0),F('.514')**2)])
caps=['.86','.862','2.601','6.5','3.537','.776','.891','.983','.785','2.27928','.052']
for name,v,t,c in zip(('I1','I1-refined','I2','I3','I3-refined','I4','I196','I193','I200','Centered','V-square'),total,tails,caps):
    u=10**8*(F(v,B)+t)
    print(name,'upper in hundred-millionths',up(u.numerator,u.denominator),'target',c)
    check(u<10**8*F(c),name)
