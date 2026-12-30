"""Rational checks of a local rectangle and the exterior Holder comparison."""
from fractions import Fraction as Q

lo, hi = Q("3.14159"), Q("3.14160")
one = Q(1)
def check(flag):
    if not flag:
        raise ArithmeticError("strict bound failed")

def power(x,p):
    """Enclose x**p with integer powers and bisection, width 1e-8."""
    n, d = p.numerator, p.denominator
    scale = 10**8
    l, u = 0, 4*scale
    check(0 < x**n < 4**d)
    while u-l > 1:
        j = (l+u)//2
        if Q(j,scale)**d <= x**n:
            l = j
        else:
            u = j
    return Q(l,scale), Q(u,scale)

def D(p):
    return 4/Q("5.5")*(1/(1+p)-Q(".178")*(1+p/2))

def height(y):
    return (one/6-Q(".11237"))*y*y-(one/180+Q("2.58")/(4*Q("2.63")**4))*y**4

def angle(a,y,q2):
    e = a*y*y
    check(0<e<one/2 and 0<q2<1)
    return a*y*(1+q2)*(1+e/(1-2*e))

def row(values):
    l,p,y,M,A,m,b,delta,h0,h,mu,v,L,w,mu2,v2,L2 = map(Q,values)
    check(power(2*M,-l)[1] < 1-l*D(l))
    e = M*M*y*y
    check(angle(M*M,y,(y/(1/M-y))**2)<h0)
    r2 = (1/M**2-y*y)/(1+2*y*h0)
    check(r2>1 and angle(M*M,y,y*y/r2)<h)
    k = p*h
    check(k<1 and 3*M*M*y> b > one/2)
    z = 2*(1+y)/(1-y)
    for j in range(5):
        u = (one/4+z*z/4+(2*h+3*M*M*y-one/2+k/4)*k)/(1-e)
        z = 2*y*M*k+y*y*M*u
    check(u<mu and z<v)
    check(one/4+v*v/4+(3*M*M*y-one/2+k/4)*k+e*mu/2<L)
    check((L/2+p*M*M*(1+e/(1-2*e))-(one/6-y*y/180))*y*y<delta)
    a = Q(".55")
    check(2*a*(1-delta-mu/2*a*a*(one/3+a*a/(10*(1-a*a))))>m)
    B = 1-m/Q("5.55")
    check(lo*(1-delta)/Q("5.55")>b)
    # -log M < 0.21 by the lower Taylor sum for exp(0.21).
    x = Q(".21")
    check(1+x+x*x/2+x**3/6 > 1/M)
    check(power(M,-p)[1]<Q("1.05"))
    check(A*B<Q(".41") and B>Q(".8"))
    # exp(0.8) <= 1+0.8+0.8^2/(2*(1-0.8/3)).
    x = Q(".8")
    check((1+x+x*x/(2*(1-x/3)))*A*B<1)
    check(Q(".21")**2*Q("1.05") < B*x*x/4)
    for s in (l,p):
        gap = power(M,-s)[0]-Q(".2")*power(a,s)[1]/(1+s)-B*power(A*B,-s/2)[1]
        check(gap > Q(".00025"))
    check(angle(A,y,y*y)<w)
    k2 = p*w
    check((b*(1-b)+v**2/4+(2*w+3*M*M*y-b)*k2)/(1-e)<mu2)
    check(2*y*M*k2+y*y*M*mu2<v2)
    check(b*(1-b)+v2**2/4+(3*M*M*y-b)*k2+e*mu2/2<L2)
    check(L2/2+p*A*(p/(1+p)+A*y*y/(1-2*A*y*y))<Q(".165")<one/6-y*y/180)
    print("Exterior comparison", l, p, "height", y, "passed")

def global_checks():
    f = [one, -Q(".390"), Q(".008"), -Q(".037")]
    mass = sum(x*y/(2*(i+j)+1) for i,x in enumerate(f) for j,y in enumerate(f))
    check(mass/Q("1.047")>Q(".731"))
    check(hi/(Q("2.63")*Q("1.1419"))<Q("1.047"))
    check(2*lo/Q("1.14191")>Q("5.5"))
    check(2*hi/Q("1.1419")*Q("1.0075")<Q("5.55"))
    z,term,h = Q("2.14"),one,one
    for j in range(1,17):
        term *= z/j
        h += term
    check(Q("1.0075")/(1-1/h)<Q("1.1419"))
    check(height(Q("1.07"))>Q(".03"))
    check(height(Q(".28"))>Q(".152")/64)
    check(height(Q(".32"))>Q(".168")/36)
    print("Exterior mass, real integral and height comparisons passed")

global_checks()
for values in [
 ["1/8","1/6",".32",".847",".492","1.067",".559",".011",".30",".28",".32",".056",".274",".19",".29",".045",".264"],
 ["1/6","1/5",".38",".828",".485","1.0543",".553",".021",".356",".336",".36",".087",".295",".230",".321",".068",".276"],
 ["1/5","2/9",".38",".814",".47","1.0543",".553",".021",".34",".32",".352",".086",".289",".221",".312",".068",".274"]
]:
    row(values)

p,d = Q("2/9"), Q(".18")
x = (1+1/d)*hi**2*p*p/8
check(0<x<Q(".4"))
s = sum(x**j/Q(j*(2*j+1)) for j in range(1,9))
s += x**9/(9*19*(1-x))
check(d*Q(".269")*s < Q(".1502")*p*p < Q(".00742") < height(Q(".38")))
print("Tilted moment and 2/9 cutoff passed")
