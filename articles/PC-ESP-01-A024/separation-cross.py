"""An adaptive proof of the separated-deficit bounds using python-flint 0.9.0."""
from fractions import Fraction as Q
from flint import arb,ctx

ctx.prec=192
# Each band uses equal rational cells. Column 3 is a count.
layout=[(61,100,12,0,200,300,30),(100,160,15,0,155,300,36),
        (160,256,19,0,125,300,40),(256,400,29,0,100,300,45),
        (400,512,22,0,85,330,45),(512,640,31,1,120,280,36),
        (640,768,38,1,100,250,33),(768,864,38,2,118,140,28),
        (864,928,38,2,116,80,26),(928,960,22,2,110,50,21),
        (960,987,36,2,105,25,17)]
def ball(r):
    return arb(r.numerator)/r.denominator

def one(left,right,choice,uu,zz,yy):
    p=1+ball(left)/1024
    P=1+ball(right)/1024
    u=Q(uu,100)
    z=ball(Q(zz,10000))
    y=ball(Q(yy,1000))
    k,lam,a=[(3,Q(1,2),Q(5,8)),(3,Q(3,4),Q(13,16)),(2,Q(4,5),Q(4,5))][choice]
    coeffs=[a,(1-a)/(k*k)]
    shifts=[u*2*lam/a,u*2*(1-lam)/(k*coeffs[1])]
    M2=ball(lam+(1-lam)*k*k)
    assert min(shifts)>=1 and max(shifts)<=16
    H=ball(Q(328987,100000))-ball(Q(51,50))*(2-P)
    B,A,T=map(lambda i:ball(Q(i,100)),(165,167,223)if left>=864 else(209,211,283))
    def enough(B0):
        C=ball(Q(B0,2**28))
        if C<=ball(sum(coeffs)):return False
        L=C/(2*ball(u)*(1-z))
        d=1-ball(sum(coeffs))/(2*ball(u)*L)
        if not (k*L*y<1 and 2*d>1):return False
        U=T*y*y*(1+M2*L*L)
        g=ball(Q(328986,100000))*p-H*(1+L/(2*ball(u)))
        g-=y*y*(ball(Q(42,25))+(A+B*L/(2*ball(u)))**2/(d*(p-1)))+U*U/z
        return 1000*g>1
    # A dyadic trial value can be proposed by any method.
    seeds=[i for i in range(1,32*32) if enough(i*2**23)]
    assert seeds
    lo,hi=seeds[-1]*2**23,(seeds[-1]+1)*2**23
    while hi-lo>1:
        mid=(lo+hi)//2
        if enough(mid):lo=mid
        else:hi=mid
    assert enough(lo),(left,right,choice)
    C=ball(Q(lo,2**28))
    def pw(x):
        return arb(0) if x==0 else (P*ball(x).log()).exp()
    def d0(x):
        return ((P/2)*ball(1+x*x).log()).exp()-1
    def values(x):
        n=sum(ball(c)*(pw(1+t*x)+pw(abs(1-t*x))-2)/2 for c,t in zip(coeffs,shifts))
        f=d0(x)
        assert C*f>n,(left,right,x,lo)
        return n,f
    r,s=Q(1,17),Q(10)
    assert max(shifts)*r<=1
    assert C*d0(s)>sum(ball(c)*d0(s*t)for c,t in zip(coeffs,shifts))
    stack=[(r,s,values(r),values(s))]
    count=0
    while stack:
        v,w,(nv,fv),(nw,fw)=stack.pop()
        # Interpolate d0 in the square of the argument, the numerator in the argument.
        # At the mixed Bernstein coefficient the square is replaced by v*w.
        mix=(ball(w)*fv+ball(v)*fw)/ball(v+w)
        if 2*C*mix>nv+nw:
            count+=1
            continue
        assert w-v>Q(1,2**22)
        t=(v+w)/2
        middle=values(t)
        stack.extend([(v,t,(nv,fv),middle),(t,w,middle,(nw,fw))])
    return count

def main():
    prev=61
    cells=leaves=0
    for lo,hi,n,*v in layout:
        assert prev==lo<hi and not lo<864<hi
        step=Q(hi-lo,n)
        subtotal=sum(one(lo+j*step,lo+(j+1)*step,*v) for j in range(n))
        print(lo,hi,v[-1],n,subtotal)
        cells+=n
        leaves+=subtotal
        prev=hi
    assert prev==987
    print("Cells",cells,"leaves",leaves)
if __name__=="__main__":
    if not __debug__:raise SystemExit("Run with assertions enabled")
    main()
