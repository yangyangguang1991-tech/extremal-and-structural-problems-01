"""An independent enclosure using u=3.9*v^3. Only integer and fraction arithmetic."""
from fractions import Fraction as Q
from math import isqrt
from collections import Counter

def require(ok):
    if not ok:
        raise ValueError("Failed exact check")
def upper(y):
    grid=10**13
    m=isqrt(y.numerator*grid**2//y.denominator)
    return Q(m+1,grid)
def enclose():
    c=Q("3.9")
    todo=[(Q(0),Q(1),0)]
    count=empty=depth=mass=0
    limits=(Q("5.985"),14-Q(1,12),Q("12.872")-Q(1,12),Q("13.999"))
    maxima=[Q(0)]*4
    while todo:
        a,b,k=todo.pop()
        depth=max(depth,k)
        lo=c*a**3
        if lo>1:
            empty+=1
            mass+=b-a
            continue
        u=min(1,c*b**3)
        h=upper(min(Q(1,7),(1-lo**2)/6))
        x=upper(upper((1-a*a)**3))
        f=56*h*upper(h*(x**4*h+x*x*u))+8*h*u
        g=14*x**4*h*h+28*x*x*h*u+8*x*u*upper(h*u)+u*u
        def H(w,z):return 14*(1+6*w*w)*h*h+w*z*f+z*z*g
        values=[g,H(0,Q("1.453")),H(Q("0.20004"),Q("1.221")),H(0,Q("1.458"))]
        if all(x<y for x,y in zip(values,limits)):
            maxima=list(map(max,maxima,values))
            count+=1
            mass+=b-a
        else:
            require(k<25)
            mid=(a+b)/2
            todo.extend([(a,mid,k+1),(mid,b,k+1)])
    require(mass==1)
    print("Accepted, empty, depth",count,empty,depth)
    print("Upper bounds in trillionths",*[-((-x*10**12)//1) for x in maxima])

def constants():
    require(Q(4,9)**3*12/16==Q(16,243))
    require(Q(243,16)<Q("3.9")**2)
    require(3*Q(1,5)**8<Q(1,125000) and 2*(3*Q(1,5)**8)**2<Q(1,2000)**3)
    require(3*(Q(2,125000)+Q(1,2000))<Q("0.002"))
    require(Q("0.38")**3*Q("1.38")<Q("0.28")**2)
    t=Q(1,100000)
    zeta=3*t**8
    eps=Q(1,1000000)
    require(2*zeta*zeta<(eps/3-2*zeta)**3)
    w=Q("1.0002")*t
    z=Q("1.458")+eps
    surplus=84*w*w+19*w*z+6*(z*z-Q("1.458")**2)+Q("28.2")*t*t
    require(surplus<Q(1,2000))
    print("Small positive tail covered through",t,"scaled error below",Q(1,2000))

def examples():
    # Count intersections by a finite state recurrence, without subset inversion.
    masks=[sum(1<<x for x in range(8) if ((x&m).bit_count()+b)%2==0) for m in range(8) for b in range(2)]
    require(len(set(masks))==16)
    cnt=Counter({255:1})
    for n in range(1,32):
        now=Counter()
        for S,times in cnt.items():
            for g in masks:
                now[S&g]+=times
        cnt=now
        require(sum(cnt.values())==16**n)
        if (n+1)%4 or n<11:continue
        j=(n+1)//4
        D=8**j
        score=0
        for M,times in cnt.items():
            for T in masks:
                if (T|M)!=255:continue
                for L in masks:
                    u=(T&M&L).bit_count()
                    v=(T&M).bit_count()-u
                    score+=times*D**u*(D//8)**v
        pi=Q(score,(D**2+(D//8)**2+16**j)**4)
        if j==4:require(pi==Q(207028559724278493875032747,222920766396067484987817984))
        print(16**j+2,pi)

if __name__=="__main__":
    enclose()
    constants()
    examples()
