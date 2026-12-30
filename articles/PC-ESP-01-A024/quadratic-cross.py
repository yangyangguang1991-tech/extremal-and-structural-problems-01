"""Separate ball-arithmetic proof for quadratic remainders, python-flint 0.9.0."""
from fractions import Fraction as Q
from flint import arb,arb_series,ctx
from math import factorial

ctx.prec=192
ctx.cap=37
# Equal cells per band. The third field is the number of cells.
layout=[[61,80,12,1,310,150,23,34],
        [80,110,18,1,300,150,24,38],
        [110,150,24,1,280,148,24,44],
        [150,200,16,1,250,140,25,51],
        [200,256,14,1,165,102,25,58],
        [256,320,16,1,155,103,26,66],
        [320,400,19,1,140,100,27,75],
        [400,512,27,1,122,98,28,80],
        [512,600,21,1,112,99,29,85],
        [600,700,30,1,103,99,30,87],
        [700,784,25,1,100,103,31,85],
        [784,864,31,1,100,110,32,76],
        [864,928,37,2,155,150,33,71],
        [928,960,37,3,225,208,33,68],
        [960,987,32,3,212,190,33,61]]

def ball(q):
    return arb(q.numerator)/q.denominator

def certify(left,right,shape,m1,L,beta,yy):
    p=1+ball(left)/1024
    P=1+ball(right)/1024
    m=Q(m1,100)
    k,a,v=[(3,Q(5,8),Q(5)),(3,Q(13,16),Q(13,3)),(2,Q(4,5),Q(2))][shape-1]
    coeffs=[a,(1-a)/k**2]
    shifts=[m,m*v]
    speeds=[Q(L,100),Q(k*L,100)]
    assert min(shifts)>=1 and max(shifts)<=16 and max(speeds)<=Q(9,2)
    assert 0<beta<=50
    def power(x):return arb(0)if x==0 else (P*ball(x).log()).exp()
    def d0(x):return ((P/2)*ball(1+x*x).log()).exp()-1
    def raw(x):
        n=sum(ball(c)*(power(1+t*x)+power(abs(1-t*x))-2)/2 for c,t in zip(coeffs,shifts))
        return n,d0(x)
    r,s=Q(1,17),Q(10)
    tail=sum(ball(c)*d0(t*s)for c,t in zip(coeffs,shifts))
    # The samples only propose a constant. All inequalities are checked below.
    candidates=[float(tail/d0(s))]
    for i in range(721):
        x=float(r)*(170**(i/720))
        f=float(P)
        num=sum(float(c)*((1+float(t)*x)**f+abs(1-float(t)*x)**f-2)/2 for c,t in zip(coeffs,shifts))
        candidates.append(num/((1+x*x)**(f/2)-1))
    C=arb(int(max(candidates)*1.00009*2**32)+1)/2**32
    assert C>ball(sum(coeffs))and C*d0(s)>tail
    def values(x):
        n,f=raw(x)
        assert C*f>n,(left,right,x)
        return n,f
    stack=[(r,s,values(r),values(s))]
    count=0
    while stack:
        v,w,(nv,fv),(nw,fw)=stack.pop()
        mix=(ball(w)*fv+ball(v)*fw)/ball(v+w)
        if 2*C*mix>nv+nw:
            count+=1
            continue
        assert w-v>Q(1,2**22)
        t=(v+w)/2
        middle=values(t)
        stack.extend([(v,t,(nv,fv),middle),(t,w,middle,(nw,fw))])
    mu=2/p
    weights=[ball(c)/C for c in coeffs]
    d=1-sum(weights)
    assert d>0 and sum(a*ball(t*t)for a,t in zip(weights,shifts))<8
    A=d*(p-1)
    B=arb(0)
    x=arb_series([0,1])
    PP=arb_series([A])
    QQ=arb_series([0])
    RR=arb_series([d])
    SS=arb_series([0])
    for b,m,l in zip(weights,shifts,speeds):
        u=ball(m)
        h=b*(p-1)*((p-2)*u.log()).exp()
        A+=h
        B+=h*u*u
        sn,cs=(x*ball(l)).sin_cos()
        PP+=cs*h
        QQ+=sn*(h*u)
        RR+=cs*b
        SS+=sn*(b*u)
    assert A>arb(1)/64 and B>arb(1)/64 and A<1
    J=A-PP**2/A-QQ**2/B
    ch,sh=(x.exp()+(-x).exp())/2,(x.exp()-(-x).exp())/2
    def at(r):
        mult=1-r*ball(Q(beta,100))
        X=ch*mult-RR
        Y=sh*mult-SS
        u=X*PP/A+Y*QQ/B-J/mu
        v=((X*mu+PP)**2/A+(Y*mu+QQ)**2/B-A)/(2*mu)
        return u,v
    u0,v0=at(0)
    up,vp=at(1)
    um,vm=at(-1)
    assert 0 in u0[0] and 0 in v0[0]
    gap=[arb(0)for _ in range(20)]
    beta=ball(Q(beta,100))
    gap[:3]=p/6-beta,arb(1)/125-beta*p/6,-beta/125
    slope=[arb(0)for _ in range(20)]
    for j in range(19):
        n=2*j
        if j:
            gap[j-1]-=v0[n]/(n+1)
            for r,c in enumerate([u0[n],(up[n]-um[n])/2]):
                slope[j-1+r]+=j*(c if j==1 else c.min(arb(0)))
        gap[j]-=(vp[n]-vm[n])/(2*(n+1))
        gap[j+1]-=((vp[n]+vm[n])/2-v0[n])/(n+1)
    w=ball(Q(987*yy*yy,10**8))
    assert w<arb(2)/25
    R=arb(102)/987*(2-P)
    # Interval evaluation on eight separate pieces in the squared height.
    def evaluate(f,t):
        val=f[-1]
        for a in reversed(f[:-1]):val=val*t+a
        return val
    combined=[g+R*c for g,c in zip(gap,slope)]
    for i in range(8):
        t=arb(2*i+1,1)*w/16
        assert evaluate(slope,t)>arb(1)/2
        assert evaluate(combined,t)>arb(1)/10000,(left,right,i,evaluate(combined,t))
    return count

def main():
    prev=61
    cells=leaves=0
    assert 2*10**6*19*9**38*Q(2,25)**18/factorial(38)<Q(1,10**12)
    for lo,hi,n,*data in layout:
        assert prev==lo<hi<=987
        step=Q(hi-lo,n)
        subtotal=sum(certify(lo+j*step,lo+(j+1)*step,*data)for j in range(n))
        print(lo,hi,data[-1],n,subtotal,flush=True)
        cells+=n
        leaves+=subtotal
        prev=hi
    assert prev==987
    print("Cells",cells,"leaves",leaves)
if __name__=="__main__":
    if not __debug__:raise SystemExit("Run with assertions enabled")
    main()
