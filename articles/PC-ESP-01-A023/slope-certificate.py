"""Rational certificate for the stationary-height argument. Python 3.10+."""
from fractions import Fraction as F
from math import isqrt, factorial

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

def ns(s):
    return tuple(map(F,s.split()))

def root(x):
    n=isqrt(int(x*10**20))
    return F(n,10**10)

def powi(x,p):
    # A positive rational power bracketed by adjacent decimal grid points.
    a,b=p.numerator,p.denominator
    m,n=0,2*10**10
    y=x**a*10**(10*b)
    assert 0<y<n**b
    while m+1<n:
        j=(m+n)//2
        if j**b <= y:
            m=j
        else:
            n=j
    return F(m,10**10),F(n,10**10)

def ex(x):
    return sum(F(x)**i/factorial(i) for i in range(31))

def logup(x):
    # Upper bound for -log(1-x).
    assert 0<x<F(".6")
    return sum(x**i/i for i in range(1,41))+x**41/(41*(1-x))

def Q(y):
    return (F(1,6)-F(".11237"))*y*y-(F(1,180)+F("2.58")/(4*F("2.63")**4))*y**4

def phase():
    pi,pc,d=ns("3.14160 1/3 .30")
    x=(1+1/d)*pi**2*pc**2/8
    assert 0<x<1
    s=sum(x**j/(j*(2*j+1)) for j in range(1,25))+x**25/(25*51*(1-x))
    assert F(".269")*d*s<F(".02012")<Q(F(".665"))
    assert F(".02012")/pc<F(".0604")
    assert Q(F("1.07"))>F(".03")
    assert F("1.02012")/(1-1/ex("2.6"))<F("1.1419")*F(".99")
    assert F(".23")**2/24<F(".009")
    assert 2*pi*F("1.02012")/F("1.1419")<F("5.62")
    c=F(".021")
    assert (33*c-3)**2<20*(48*c*c+12*c)
    assert F(1,180)-F(".665")**2/945>F(".005")
    # If k/Y < 1/12, the first-variation upper bound is too small.
    y=F(".665")
    assert 1/F(24)>y/45+y/576+y**3*(F(5,12)/F("1.30"))**2/4
    print("Phase, bridge, polynomial and slope bounds passed.")

def deficit(L,H,R):
    v=1-R*R/F("2.63")**2
    u=root(v)
    # A lower bound for (1-h)*g0 + h*atanh(u) - h*u/(1-u^2).
    h=H*H/(2*F("2.63")**2)
    g=sum(v**j/j for j in range(2,81))/4
    t=u*sum(v**j/(2*j+1) for j in range(61))
    G=((1-h)*g+h*(t-(u+F(1,10**10))/(1-v)))/2
    assert G>0 and G+3*Q(L)>F(".0604"),(L,H,R)
    return G+3*Q(L)-F(".0604")

def test(L,H,R,l,p,M,A1,A2):
    y=H**2
    t=y/R**2
    c=t+F(".021")
    a=F(".60")
    def beta(A):
        x=2*A*y
        return (1+t)*logup(x)/2
    assert R>H and M*H<1
    assert powi(2*M,-l)[1] < 1-l*F(4)/F("5.5")*(1/(1+l)-F(".178")*(1+l/2))
    assert ex(".26")>1/M and powi(M,-p)[1]<F("1.1")
    for old,new in [(M*M,A1),(A1,A2)]:
        b=beta(old)
        mu=(1+t)/3+max(F(0),2*y/3-l)*b/y
        delta=p*b/2+c*y/12
        m=2*a*(1-delta-mu*a*a/2*(F(1,3)+a*a/(10*(R*R-a*a))))
        D=1-m/F("5.62")
        assert F(".78") < D < 1
        assert (1+F(".8")+F(".8")**2/(2*(1-F(".8")/3)))*D*new<1
        assert F(".26")**2*F("1.1")<D*F(".8")**2/4
        for u in (l,p):
            gap=powi(M,-u)[0]-2*a*powi(a,u)[1]/(F("5.5")*(1+u))-D*powi(D*new,-u/2)[1]
            assert gap>0,(str(l),str(H),str(new),float(gap))
    b=beta(A2)
    assert b>y/(12*l)
    def f(x):
        r=1/(1+t+x+x*x/3)
        return r/(1+p)-F(1,2)+l*r*r*x/(2*(1+p)**2)
    assert f(b)>0
    g=min(f(y/(12*l))/12,l*b/y*f(b))-c/12+F(".005")*L*L
    assert g>0,(L,l,float(g))
    return g

if __name__=="__main__":
    phase()
    heights=list(map(ns,[
        "0 .30 1.30", ".30 .40 1.42", ".40 .45 1.50", ".45 .50 1.58",
        ".50 .53 1.65", ".53 .56 1.71", ".56 .59 1.78", ".59 .61 1.85",
        ".61 .63 1.95", ".63 .65 2.05", ".65 .665 2.15"]))
    bands=list(map(ns,["2/9 .28 .806 .516 .496",".28 .31 .785 .476 .470",".31 1/3 .775 .464 .460"]))
    for arr,start,stop in [(heights,"0",".665"),(bands,"2/9","1/3")]:
        assert arr[0][0]==F(start) and arr[-1][1]==F(stop)
        assert all(a[1]==b[0] for a,b in zip(arr,arr[1:]))
    margins=[deficit(*row) for row in heights]
    bounds=[test(*row,*band) for row in heights for band in bands]
    print("Height intervals",len(heights),"rectangles",len(bounds))
    for title,values in [("Zero exclusion",margins),("Stationarity",bounds)]:
        print(title,"minimum margin rounded down in millionths",int(10**6*min(values)))
