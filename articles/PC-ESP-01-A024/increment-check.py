"""Dyadic-free integer bounds for the logarithmic increment. Python 3.10+."""
from fractions import Fraction as F
from math import isqrt, factorial
if not __debug__:
    raise RuntimeError("Use assertions.")
S=10**12
def up(a,b):
    return (a+b-1)//b
def sm(a,b):
    assert b<=a<=2*b
    x=(a-b)*S//(a+b)
    u=x
    total=0
    for i in range(16):
        total+=u//(2*i+1)
        u=u*x*x//(S*S)
    return 2*total+1000
def ln(a):
    assert a>=S
    v=0
    while a>2*S:
        a=up(a,2)
        v+=1
    return v*L2+sm(a,S)
L2=sm(2,1)
def cos(v,n):
    return sum((-v*v)**j/factorial(2*j) for j in range(n+1))
pilo,pihi=F('3.14159265358'),F('3.14159265360')
def grid(N=256,m=512):
    # Lower and upper cosines at j*pi/(2m).
    low=[max(0,(S*cos(pihi*j/(2*m),9)).__floor__()) for j in range(m+1)]
    high=[(S*cos(pilo*j/(2*m),10)).__ceil__() for j in range(m+1)]
    total=0
    for i in range(N):
        for side in (0,1):
            for j in range(m):
                k=2*m*i+(2*m-1-j if side else j)
                t=k*3141592653580//(2*m)
                T=up((k+1)*3141592653600,2*m)
                s=low[m-j]
                b=high[m-j-1]
                if i==0 and side==0:
                    J=up(T,3)+6800000000
                else:
                    u=up(b*S,t)
                    if side:
                        v=high[j]+u
                    else:
                        v=max(high[j]-s*S//T,u-low[j+1])
                    J=up(v*S,t)+min(6800000000,up(54000000000*S,t))
                if j:
                    y=up(J*T,s)
                    x=up(isqrt(S*S+up(y*y,11))+1-S,2)
                    g=ln(S+x)-x*S//(2*(S+x))
                else:
                    g=S+ln(S+up(J*T*m,6*S))
                assert g>=0
                total+=up(J*J*g,S*S)
    finite=F(total,S*m)
    tail=2*(F('1.06')/pilo)**2*(1+F('1.06')/6)/(N-1)
    print('Cells',2*m*N,'finite upper in millionths', (finite*10**6).__ceil__(),
          'tail upper', (tail*10**6).__ceil__())
    assert finite+tail<F('.0485')
def ex(x,top=False):
    x=F(x)
    assert 0<=x<=11
    return sum(x**j/factorial(j) for j in range(46))+(2*x**46/factorial(46) if top else 0)
def D(h):
    c=F(3,40)
    b=c*(h+h*h/2)-(h**3/6+h**4/24)/120
    assert b>0
    return c-b/(ex(h)-1)
def loglow(v):
    x=(v-1)/(v+1)
    return 2*sum(x**(2*j+1)/(2*j+1) for j in range(16))
def check():
    p=F('1.974')
    e=2-p
    t=e/(p-1)
    one=F(1)
    assert t<F('.0267')
    assert F('.423')+e*F('.874')<F('.446')
    assert 1+e*F('.446')<F('1.012')
    assert F('.874')-(F('.422')/F('1.012'))**2<F('.701')
    assert (1+t)*F('.012')<F('.013')
    assert F('.874')**224*13**11<F('.992')**235
    assert 1+F('.423')*2*e+F('.992')*(2*e)**2/2<F('1.025')
    high=0
    for i in range(400,900):
        h=F(i,250)
        r=1/ex(h/2)
        rl=1/ex(h/2+F('.002'),True)
        rr=rl*rl
        c=F('.038') if i<500 else F('-.044')
        mean=F('.577')+loglow(h)+1/(1+h)
        v=((1+r*r)*F('.823')-2*(rl if c>0 else r)*c+r*r/2)/(1-r*r)
        v-=rr*mean+(rr*mean/(1-rr))**2
        high=max(v,high)
    assert high<F('.92')
    assert ex('0.471')>F('1.6')
    assert F('.578')+F('.471')+F('.625')<F('.43')*(ex('1.6')-1)
    assert ex('1.07')>F('2.9')
    assert F('.92')*ex(F('1.5')*t,True)<F('.958')
    assert (1-1/(1+(F('.4')*p)**2/6)**2)/((2+t)**2*(1+t))>F('.04')
    assert D(F('1.6'))-(F('.958')+F('.701')-F('.04'))*t/2>F('.0006')
    assert D(F('3.6'))-(F('1.432')**2*ex(F('2.57')*t,True)+F('.701'))*t/2>F('.0006')
    lower=min((1+F(2,3)*F(i,1000)**2)*D(F(i+1,250))/F(i+1,1000)**2 for i in range(400))
    assert lower>F('.154')
    assert ex((1+t)*F('.8')**2/6,True)<F('1.12')
    assert (1+t)*F('1.12')*4/6<F('.77')
    assert F('1.12')*(4*(one/6-1/(3*(2+t)))+16*F('.16')/90)<F('.044')
    assert (one/3-F('.64')/15)/(1+t)**3>F('.26')
    assert F('.922')*2/3-F('.044')+F('.154')>F('.724')
    assert ex(F('.027')*t,True)*(1+3*t/2)*F('.027')**2*F('.70')<F('.001')
    assert 1+3*t/2<F('1.041')
    assert F('.701')*F('.77')+2*F('.46')*F('.044')-F('.987')*F('.26')+F('1.041')*F('2.606')+F('.001')-F('.724')<F('2.32')
    assert F('3.14')**987*F('.12')**500>1
    assert 2+F('1.012')/F('.88')<F('3.2')
    rho=one/2-e/p
    assert F('3.2')/p**2/ex(10*p*rho)*(2/rho**2+2*e/p/rho**3)<F('.022')**2
    assert 10*ex(10*e,True)<13 and ex(e*F('.42'),True)<F('1.011')
    assert F('.992')-F('.84')*F('.422')+F('.42')**2*F('1.025')<F('.905')**2
    assert (F('.927')*F('1.011'))**2<1-(13*F('1.011')*e)**2
    assert ex(t*(F('1.027')/5)**2/2,True)<F('1.001')
    assert (3+t+F('.432'))*ex(F('.216')*t,True)<F('3.5')
    rest=F('.154')-F('1.16')*t-(1+t/2)*F('1.001')*(F('.0485')+22*e**2)-F('1.954')*e
    assert rest>F('.006')
    print('Variance ceiling in millionths',(high*10**6).__ceil__())
    print('Small-height margin in millionths',int(rest*10**6))
if __name__=='__main__':
    grid()
    check()
    print('All increment checks passed.')
