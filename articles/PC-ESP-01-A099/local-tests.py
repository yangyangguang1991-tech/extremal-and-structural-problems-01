"""Rational endpoint checks for the three-site trace estimate."""
from fractions import Fraction as Q
def require(ok):
    if not ok:raise ArithmeticError("Endpoint inequality")
def cubic(x):return 2-16*x+29*x*x-3*x**3
def test():
    d=Q(9,50)
    require(1/d-3==Q(23,9) and 6*d/(1-3*d)==Q(54,23))
    require(16766**2-4*8874*7935==-562004)
    for x in (0,Q(1,2),1):
        w=(3-Q(14,5)*x)*(Q(23,9)-Q(54,23)*x)-2*x*(1-x)
        require(w*1035==8874*x*x-16766*x+7935)
    a=Q(3749,20000)
    b=Q(9373,50000)
    require(0<a<b<Q(19,100) and cubic(a)>0>cubic(b))
    require(-16+58*b<0)
    # Direct uniform constants for the rational threshold.
    eta=Q(2353,10000)
    c=1/(1-3*a)
    h=1+c-eta
    first=1-a*(c+h)
    second=1-a*(c+h/3)-2*a
    third=1-eta-(1-a)/(2-5*a)
    require(0<eta<1 and h>0 and min(first,second,third)>0)
    cmax=1/(1-3*b)
    etamin=1-(1-b)/(2-5*b)
    require(etamin>0 and 1-b*(cmax+(1+cmax-etamin)/3)>2*b)
    for v in (a,b,Q(1,10),0):
        v=Q(v)
        require((1-v*(2/(1-3*v)+(1-v)/(2-5*v)))*(1-3*v)*(2-5*v)==cubic(v))
    print("Threshold for squared overlap",1-a)
    print("Margins for double compression, averaged denominator and trace",first,second,third)
    print("Polynomial signs",cubic(a),cubic(b))
    print("Base discriminant",-562004)
if __name__=="__main__":test()
