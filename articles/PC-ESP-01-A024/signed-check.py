"""Signed projection and a centered real Hessian. Python 3.10 or later."""
from fractions import Fraction as F
from pathlib import Path
import runpy
if not __debug__:
    raise RuntimeError("Enable assertions.")
m=runpy.run_path(str(Path(__file__).with_name('increment-check.py')))
D,ex,lo,hi=[m[n] for n in ['D','ex','pilo','pihi']]
p=F('1.97')
e=2-p
t=e/(1-e)
s=1+t
one=F(1)
def loglower(x,n=12):
    assert x>=1
    v=(x-1)/(x+1)
    return 2*sum(v**(2*j+1)/(2*j+1) for j in range(n))
def cosine():
    total=0
    for j in range(1,1601):
        u=F(j,1000)
        h=1+u*u
        b=1-2*F('.43')**2*u*u
        assert b>0
        total+=int(10**12*b*loglower(4/h,7)**2/(4*h))
    h=1+F('1.6')**2
    assert ex(F('.117'))>4/h and F('.117')**2/(4*h)<F('.001')
    val=2*(F(total,10**15)-F('.0016'))/hi-F('.068')/(F('.4')*lo)
    assert val>F('.111')
    print('Cosine lower in millionths',int(val*10**6))
def heights():
    assert 1+F('.03')*F('.45')<F('1.014')
    assert F('.423')+F('.03')*F('.874')<F('.45')
    assert F('.014')*s<F('.015')
    assert F('.874')-(F('.422')/F('1.014'))**2<F('.701')
    assert (1-1/(1+(p*F('.4'))**2/6)**2)/((2+t)**2*s)>F('.042')
    assert ex(F('.694'))>2
    tilt=ex(F('1.5')*t,True)
    low=1
    for i in range(400,900):
        h=F(i,250)
        c=F('.111') if i<430 else (F('.038') if i<500 else F('-.044'))
        r=1/ex(h/2)
        R=1/ex(h/2+F('.002'),True)
        u=r*r
        v=R*R
        L=F('.577')+loglower(h)+(h+3)/(h*h+4*h+2)
        A=((1+u)*F('.823')-2*(R if c>0 else r)*c)/(1-u)
        B=u/2+u*u/(8*(1-u))
        X=v/(1-v)*(L-u*F('.694'))
        Y=v*v/2*loglower((1+2*h)/(1+h))
        assert X>0
        V=A+B-X-Y-(v*L/(1-v))**2
        assert V>0
        w=D(h)-(V*tilt+F('.701')-F('.042'))*t/2
        low=min(w,low)
    print('Moderate-height margin in billionths',int(low*10**9))
    assert low>F('.0001')
    assert D(F('3.6'))-(F('.701')+F('1.432')**2*ex(F('2.57')*t,True))*t/2>F('.0001')
def small():
    assert ex(s*F('.64')/6,True)<F('1.12')
    assert s*F('1.12')*4/6<F('.77')
    assert F('1.12')*(4*(one/6-1/(3*(2+t)))+16*F('.16')/90)<F('.046')
    assert (one/3-F('.64')/15)/s**3>F('.26')
    assert F('.922')*2/3-F('.046')+F('.154')>F('.722')
    assert 1+3*t/2<F('1.047')
    assert ex(F('.027')*t,True)*(1+3*t/2)*F('.027')**2*F('.70')<F('.001')
    assert F('.701')*F('.77')+2*F('.464')*F('.046')-F('.985')*F('.26')+F('1.047')*F('2.606')+F('.001')-F('.722')<F('2.34')
    assert 2+F('1.014')/F('.88')<F('3.2') and lo**197*F('.12')**100>1
    rho=one/2-e/p
    assert F('3.2')/p**2/ex(10*p*rho)*(2/rho**2+2*e/p/rho**3)<F('.023')**2
    assert F('.874')**44*13**3<F('1.020')**94
    assert F('.874')<F('.935')**2
    assert ((F('.935')+F('1.020'))/2)**2-F('.422')**2<F('.882')**2
    assert (ex(10*e,True)-1+e)/2<F('.19')
    assert (F('.882')+F('.023'))**2<F('.923')**2*(1-F('.19')**2)
    assert ex(t*(F('1.027')/5)**2/2,True)<F('1.001')
    assert (3+t+F('.432'))*ex(F('.216')*t,True)<F('3.5')
    assert ex(F('1.28'))*F('.28')>1
    assert (2+t)*F('1.32')-F('.1')<F('2.6')
    a=1+t/2
    assert a*a*F('3.815')-((a*F('4.45'))**2-F('2.6')**2)/20<F('1.804')**2
    H=F('.923')*e
    w=F('.154')-F('1.17')*t-a*F('1.001')*(F('.0485')+22*H**2)-F('1.804')*H
    print('Small-height margin in millionths',int(w*10**6))
    assert w>F('.001')
if __name__=='__main__':
    cosine()
    heights()
    small()
    print('Signed projection comparisons passed.')
