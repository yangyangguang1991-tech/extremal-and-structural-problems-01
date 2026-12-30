"""Exact rational bounds for the analytic contraction and the resonance charts."""
from fractions import Fraction as F
import json

def require(b,tag):
    if not b:
        raise ArithmeticError(tag)

def verify():
    h=F(1,1000)
    e=F(2,100000)
    a=1/(1-2*h)
    require(a<F("1.003") and a-1<F(".0021") and a**3<F("1.01"),"reciprocals")
    for j,b in enumerate(["2.02","4.1","6.1"],1):
        require(2*j*a**(j+1)<F(b),"derivative of inverse")
    dA=(F("2.02")*h+F("4.1")*h*h+3*(F("2.02")*h+F("6.1")*h*h))/3
    dE=F("4.04")*h+F(".0042")+F("1.003")*16*h/6+F("2.02")*8*h*h/6
    require(dA<F(".0028") and dE<F(".011") and dA+dE<F(".014"),"auxiliary components")
    da=(F(".014")+F("1.003")+F("2.02")*h)/3
    require(da<F(".34") and F(".34")*(2+8*h/6)<F(".681"),"periods")
    require(2*(F("2.02")*h+F("4.1")*h*h)/3<F(".0014"),"profiles")
    require(2*dA+dE<F(".017") and (2+dE)/4<F(".503"),"closing conditions")
    require(13*e+F(".7")*h<h and 13/(1-F(".7"))<44,"invariant ball")
    require(2*h/F(".488")<F(".005") and F("1.49")-1-h>F(".488"),"momentum")
    require(44*(2*(1+4*h/6)+F(4,6))<118 and 88*F(4,6)<59,"coordinates")
    require(2*F(".68")*44**2<2700 and 2700+F(44,7)*295<4600 and 4600*e<F(1,2),"modes")
    H=44*e
    require(F(1,8)-21*H>F(".1") and F(1,8)+2*H<F(".127"),"chart")
    require(F("4.02")+F("1.003")*8/6+F("1.35")<7,"axis")
    require(7*H*H/(8*e)<F(".034"),"axis slope")
    # For 0<u<1 the exponential lies between 1+u and 1/(1-u).
    u=F(".034")*F(".251")
    require(1/(1-u)<F("1.01") and 1-u>F(".99"),"variation")
    require(F(".505")*(F(".127")+H)**2<F(".01"),"inner chart")
    require(F(".495")*(F(".25")-H)**2-F("2.02")*e>F(".03"),"outer chart")
    require(F(".495")*F(".01")**2>F("2.02")*e,"negative level width")
    print(json.dumps({"amplitude_limit":str(e),"contraction_bound":"7/10",
                      "momentum_coverage":"151/100","verified":True},sort_keys=True))

if __name__=="__main__":
    verify()
