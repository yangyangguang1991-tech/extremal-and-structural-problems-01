"""A separate verification by real balls and adaptive Bernstein coefficients."""
from flint import arb as R, ctx
from fractions import Fraction as Q

ctx.prec=160
bands=[(61,320,0,12,330,300,9400,7),(320,640,1,12,480,240,9500,8),
       (640,768,1,9,420,170,9600,8),(768,864,2,6,420,90,9800,6),
       (864,928,2,4,360,60,9850,3),(928,960,2,3,310,45,9900,2),
       (960,987,2,2,255,30,9945,1)]

def ball(x):
    return R(x.numerator)/x.denominator

def check(i,j,kind,yy,tt,bb,dd):
    p=1+R(i)/1024
    P=1+R(j)/1024
    Y=R(yy)/1000
    t=R(tt)/10000
    b=R(bb)/10000
    d=R(dd)/10000
    if kind==0:
        c=[Q(5,8),Q(1,24)]
        m=[Q(8,5),Q(8)]
        moment=5
        k=3
    elif kind==1:
        c=[Q(13,16),Q(1,48)]
        m=[Q(24,13),Q(8)]
        moment=3
        k=3
    else:
        c=[Q(4,5),Q(1,20)]
        m=[Q(2),Q(4)]
        moment=Q(8,5)
        k=2
    assert c[0]+k*k*c[1]==1 and c[0]*m[0]+k*c[1]*m[1]==2
    assert c[0]*m[0]+k**3*c[1]*m[1]==2*moment
    H=R(329)/100-R(51)/50*(2-P)
    rem=R(259)/50*ball(moment)*t*t+6*Y*Y
    def margins(C):
        J=C*(1+b)
        left=d*(1-d)-Y*Y*J*ball(sum(c))/(2*t*t)
        right=R(328986)/100000*p-H-J*H/(2*d)-(1+1/b)*rem*rem/d
        right-=33*Y*Y+(5+R(247)/100*J/d)**2*Y*Y/(d*(p-1))
        return left,right
    # Choose a sufficient constant solely from the two target inequalities.
    a,z=0,4*2**25
    while z-a>1:
        m0=(a+z)//2
        e,f=margins(R(m0)/2**25)
        if 5000*e>1 and 1000*f>1:a=m0
        else:z=m0
    C=R(a)/2**25
    e,f=margins(C)
    assert 5000*e>1 and 1000*f>1
    def power(z):
        return R(0) if z==0 else (P*ball(z).log()).exp()
    def G(u):
        return (power(1+u)+power(abs(1-u))-2)/(2*P)
    def value(x):
        return sum(ball(a)*G(z*x)for a,z in zip(c,m))
    U=Q(1,8)
    V=Q(5)
    assert max(m)*U<=1
    assert G(Q(1))*ball(sum(a*z*z for a,z in zip(c,m)))<C
    assert sum(ball(a)*power(z*V)for a,z in zip(c,m))<P*C*ball(V*V)
    stack=[(U,V,value(U),value(V))]
    passed=0
    while stack:
        l,r,left,right=stack.pop()
        assert C*ball(l*l)>left and C*ball(r*r)>right
        if 2*C*ball(l*r)>left+right:
            passed+=1
        else:
            assert r-l>Q(1,2**18)
            x=(l+r)/2
            v=value(x)
            stack.extend([(l,x,left,v),(x,r,v,right)])
    return passed

def main():
    end=61
    tests=leaves=0
    for a,b,k,y,t,u,d,step in bands:
        assert a==end
        end=b
        v=[check(i,min(b,i+step),k,y,t,u,d)for i in range(a,b,step)]
        print(a,b,y,len(v),sum(v))
        tests+=len(v)
        leaves+=sum(v)
    assert end==987
    print("Cells",tests,"leaves",leaves)

if __name__=="__main__":
    if not __debug__:raise SystemExit("Assertions must be enabled")
    main()
