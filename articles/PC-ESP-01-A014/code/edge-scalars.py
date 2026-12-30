"""Exact side inequalities for the all-height projection estimates."""
from fractions import Fraction as F
from math import factorial
if not __debug__:
    raise RuntimeError("Enable assertions.")
def atan(x, n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
lo = 16*atan(F(1,5),24)-4*atan(F(1,239),25)
hi = 16*atan(F(1,5),25)-4*atan(F(1,239),24)
assert F("3.141592653589793238") < lo < hi < F("3.141592653589794")
assert hi**2 < F("9.87")
def ex(x):
    x=F(x)
    assert 0 <= x <= 9
    lower=sum(x**j/factorial(j) for j in range(64))
    return lower,lower+2*x**64/factorial(64)
def log_pos(x):
    x=F(x)
    assert 1 <= x <= 7
    v=(x-1)/(x+1)
    lower=sum(2*v**(2*k+1)/(2*k+1) for k in range(56))
    return lower,lower+2*v**113/(113*(1-v*v))
# H_n - log n decreases to Euler's constant.
assert sum(F(1,j) for j in range(1,1025))-10*log_pos(2)[0]<F(".578")
assert log_pos("3.5")[1]<F("1.253")
assert log_pos("1.8")[1]<F(".588")
assert ex(".031")[0]*(1-1/ex("3.5")[0])>1
assert F("1.65")/(1-F("1.65")/441)<F("1.66")
a=F("1.8")
assert ex(a)[0]>6
r=(a+1)/(a*(a+2))
assert F(".578")+F(".588")+r<F("1.576") and r<F(".41")
u=1/ex(a)[0]
assert 1-u/2-u**2/(6*(1-u))>F(".91")
t=F(1,6)
assert (F("2.276")+F("3.3")/21)*t/(1-t)+(F(1,2)+F("1.65")/21)*t*t/(1-t)**2<F(".52")
assert F(21,10)**2*F(10,11)/(24*40**2)<F(1,4000)
for l,x,s in [(F(1,6),"3.3",".42"),(F(1,4),"3.1",".375"),
              (F(".3"),"2.94",".355"),(F(".32"),"2.9",".34"),
              (F(".32"),"2.7",".34")]:
    x,s=F(x),F(s)
    v=((1-s)/(1+s))**2/(1+l*x+(l*x)**2/2)
    assert x*x*v/(1-v)**2<F("1.4")
s=F(".34")
assert 2*log_pos((1+s)/(1-s))[1]<F("2.7")*F(2,3)
assert 6**33*(F(".016")*F(33,17))**17>1
assert F(".30")<(1-s)/(1+s)/ex(F(29,60))[1]
assert F(".33")>(1-s)/(1+s)/ex(F(".432"))[0]
assert F(".32")*F("2.7")/(2*s)>F("1.25")
d,e=F(".3"),F(".33")
bound=(1+d*d)/(1-d*d)*(s/6-(s/6)**3/3)-2*s*e/(F("1.25")*(1-e*e))*(F(2,36)+F(2,3*6**3))
assert 2*bound/hi>F(".035")
for n,m,L,H in [(1,2,".02367",".97446"),(3,5,".02560",".97256")]:
    assert F(".035")**n*F(".016")**(m-n)<F(L)**m
    assert F(".965")**n*F(".984")**(m-n)<F(H)**m
    assert F(L)+F(H)<F(".9985")
print("Verified constants for the endpoint, curvature and mass estimates.")
