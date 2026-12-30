"""Check the constants for 397/200 <= p < 2 with the three sinc records."""
from pathlib import Path
import json
from math import factorial
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Use assertions.")
here=Path(__file__).resolve().parent
def read(name):
    return json.loads((here/name).read_text("ascii"))
for name in ["215-integrals.json","215-check.json"]:
    a=read(name)
    assert a["scale"]==10**7 and a["upper"][0]<8600000
r=read("sinc-refined.py.stdout.txt")
assert (r["power"],r["offset"],r["cells"],r["scale"])==("1.97","4.45",1769472,10**7)
assert all(x<y for x,y in zip(r["upper"],[8740000,26060000,38150000,7760000]))
def ex(x):
    x=F(x)
    assert 0 <= x <= 12
    l=sum(x**j/factorial(j) for j in range(68))
    return l, l+2*x**68/factorial(68)
def log(x):
    x=F(x)
    assert 1 <= x <= 5
    v=(x-1)/(x+1)
    t=sum(2*v**(2*j+1)/(2*j+1) for j in range(44))
    return t,t+3*v**89
def root(x):
    from math import isqrt
    return F(isqrt((x.numerator*10**24)//x.denominator)+1,10**12)
def S(x):
    x=F(x)
    return (ex(x)[1]-1/ex(x)[1])/(2*x)
def cosh(x):
    return (ex(x)[1]+1/ex(x)[0])/2
H=sum(F(1,j) for j in range(1,8193))
assert H-13*log(2)[1]-F(1,8192)>F(".577") and H-13*log(2)[0]<F(".578")
p=F("1.985")
eps=2-p
tau=eps/(p-1)
s=1+tau
assert F(".423")+F(".86")*eps<F(".436")
assert 1+F(".436")*eps<F("1.007")
assert 1+F(".423")*F(".03")+F(".874")*F(".03")**2/2<F("1.014")
assert F(".86")-(F(".422")/F("1.007"))**2<F(".69")
def D(h):
    h=F(h)
    b=F(3,40)*(h+h*h/2)-(h**3/6+h**4/24)/120
    assert b>0
    return F(3,40)-b/(ex(h)[0]-1)
assert D("1.6")>F(".02237") and D(2)>F(".0306")
assert F(".02237")/F(".16")>F(".1398")
assert 1/ex(".8")[0]<F(".45") and 1/ex(1)[0]<F(".368") and 1/ex("1.8")[0]<F(".166")
assert log("2.9")[1]<F("1.07")
assert 1/(2*ex(2)[0])<F(".068")
def fl(t):
    u=1+F(t)**2
    a,b=log(4/u)
    return a*a/(4*u), b*b/(4*u)
assert fl(".4")[0]>F(".330") and fl("1.4")[1]<F(".008")
assert fl(".8")[0]>F(".121") and fl(".8")[1]<F(".122")
for u,v in [(".32",".31"),(".64",".59")]:
    assert F(u)-F(u)**3/6>F(v)
assert 2*(F(".31")*F(".208")+F(".59")*F(".113")-F(".068"))/F("3.142")>F(".038")
assert 2*F(".068")/F("3.14")<F(".044")
assert F(".577")+log("1.6")[0]+F(1,1)/F("2.6")>F(".22")*(ex(2)[1]-1)
def zmax(r,lb,m):
    r,lb,m=map(F,(r,lb,m))
    upper=((1+r*r)*F(".823")-2*r*lb)/(1-r*r)
    return root(upper-m*m)+root(r*r/(2*(1-r*r)))
assert zmax(".45",".038",".22")<F("1.432")
assert zmax(".368","-.044",0)<F("1.432")
assert zmax(".166","-.823",0)<F("1.432")
assert zmax(".45",".038",0)<F("1.5")
assert ex(F("2.57")*tau)[1]*F("1.432")**2<F("2.14")
assert D("1.6")-(F("2.14")+F(".69"))*tau/2>F(".003")/4
assert D(2)-(F("2.14")+F(".69"))*tau/2>F(".003")
assert S(".4")<F("1.027") and S(".4")**2<F("1.055")
assert (cosh(".4")-1)/F(".16")-F(1,2)<F(".00675")
assert S(".8")-1 < F(".7")*F(".16")
assert ex(s*F(".8")**2/6)[1]<F("1.12")
assert F("1.12")*s*F(2,3)<F(".76")
assert (1+tau/2)*ex(tau*F(".027"))[1]<F("1.009")
assert ex(tau*F(".027"))[1]*(F(".027")+(1+tau/2)*F(".027")**2)<F(".03")
assert F(".69")*F(".76")+2*F(".45")*F(".75")+F("1.008")*F("2.606")+F(".03")*F(".70")<F("3.85")
assert F("3.14")**99>1/F(".12")**50
rho=F(1,2)-eps/p
assert 10*p*rho==F("9.775")
assert F("3.2")/p**2/ex(10*p*rho)[0]*(2/rho**2+2*eps/p/rho**3)<F(".02")**2
assert 10*ex(".15")[1]<12
c=F(".42")
mm=root(F(".874")-2*c*F(".422")+c*c*F("1.014"))+F(".02")
assert mm<F(".856")
assert ex(eps*c)[1]<F("1.007")
assert (mm*F("1.007"))**2 < F(".88")**2*(1-(12*eps*F("1.007"))**2)
assert ex(tau*(F("1.027")/5)**2/2)[1]<F("1.001")
assert F(".82")*(1+F("1.91")**2)<2*F("1.91")
assert F(".82")*(1+F("1.92")**2)>2*F("1.92")
assert 1+F("1.92")**2<ex(F(".82")*F("1.91"))[0]
assert (F("1.008")*F("1.001")*F(".82"))**4*F(".776")**3<F(".685")**4
assert (3+tau+2*log("1.24")[1])*ex(tau*log("1.24")[1])[1]<F("3.5")
assert 1+(F(".8")/F("3.14"))**2<ex(".08")[0]
assert F("3.5")+F(".08")+4/(ex("1.75")[0]-1)<F("4.45")
assert root(F("3.815"))<F("1.954")
assert F(".1398")-F("1.925")*tau-F(".685")*root(F(".88")*eps)-F("1.954")*F(".88")*eps>F(".0059")
print("Certified lower factor 0.003, p from 397/200 to 2, all heights.")
