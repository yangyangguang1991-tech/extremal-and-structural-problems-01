"""Rational curvature and signed-increment bounds for Question 007.
Requires the integral bounds from grouped-sinc.py and the analytic inputs
identified in the companion note. This file uses only the Python standard library.
"""
from fractions import Fraction as F
from math import factorial as fac
def check(b,msg):
    if not b:
        raise ArithmeticError(msg)
one=F(1)
def ex(z,top=False):
    x=F(z)
    check(0<=x<=11,'exp')
    return sum(x**j/fac(j) for j in range(46))+(2*x**46/fac(46) if top else 0)
def lb(x):
    check(x>=1,'log')
    a=(x-1)/(x+1)
    return 2*sum(a**(2*j+1)/(2*j+1) for j in range(14))
def deficit(h):
    b=F('.075')*(h+h**2/2)-(h**3/6+h**4/24)/120
    check(b>0,'deficit')
    return F('.075')-b/(ex(h)-1)
# Enclose the primitive f of the signed integration-by-parts measure.
# Here the integer precision is 10^-16. Each returned f has error <10^-10.
G=10**16
def unit(a,b):
    check(b<=a<=2*b,'log scale')
    t=(a-b)*G//(a+b)
    z=t
    total=0
    for j in range(20):
        total+=2*z//(2*j+1)
        z=z*t*t//(G*G)
    return total
L2=unit(2,1)
def ordinate(i):
    # t=i/100, f=log^2((1+t^2)/4)/(4*(1+t^2)).
    X=10000+i*i
    a,b=X,40000
    shift=0
    while a<b:a*=2;shift-=1
    while a>2*b:b*=2;shift+=1
    u=unit(a,b)+shift*L2
    return (2500*u*u)//(G*X)
def sine(k,j):
    # Center k/1000, t=(2j+1)/200.
    P=31415926535897932
    x=(k*(2*j+1)*(G//100000)+P)%(2*P)-P
    y=x
    total=0
    for i in range(17):
        total+=y
        y=-(y*x*x//((2*i+2)*(2*i+3)*G*G))
    return total
check(F('3.142')**35/fac(35)<F(1,10**20),'sine tail')
check(F(3,3**41)<F(1,G),'log tail')
check(F('1.733')**2>3 and 2*ex(1,True)<F('5.44'),'stationary points')
Y=[ordinate(i) for i in range(6001)]
check(Y[-1]<G*33//10000-10**6,'cosine tail')
mins=[]
for k in range(402,431,4):
    S=F(sum((Y[i]-Y[i+1])*sine(k,i) for i in range(6000)),G**2)
    # Variation <.55 and first absolute moment <1.67. The last
    # half-step in a is bounded by .002. Use a<=.432 in each bin.
    err=F('.0033')+F('.00432')*F('.55')+F('.004')*F('1.67')+F('.000002')
    val=(S-err)/(F('3.14160')*F(k+2,1000))
    mins.append(val)
print('Cosine lower, millionths',int(min(mins)*10**6))
check(min(mins)>F('.139'),'cosine')
p=F('1.967')
e=2-p
t=e/(p-1)
s=1+t
check(t<F('.035'),'dual endpoint')
check(F('.423')+e*F('.891')<F('.453') and one+e*F('.453')<F('1.015'),'I and derivative')
check(F('.015')*s<F('.016') and F('.422')**2>F('.172')*F('1.015')**2,'N and square')
check(F('.891')-F('.172')==F('.719'),'pointwise curvature')
check((1-F('2.7')*t)*(1+t)**3>=1,'inverse cube')
# Chord in the real exponent, times the upper line for 1/(1+z)^3.
av=F('.613')+(F('2.65')-F('2.7')*F('.613'))*t/3
check(av<F('.625'),'averaged log loss')
check((1-1/(1+(p*F('.4'))**2/6)**2)/((2+t)**2*s)>F('.041'),'opposite curvature')
check(ex('.694')>2,'log two')
tilt=1+(ex(F('1.5')*t,True)-1)/3
out=[]
for i in range(400,900):
    h=F(i,250)
    c=F('.139') if i<430 else (F('.038') if i<500 else F('-.044'))
    r=1/ex(h/2)
    R=1/ex(h/2+F('.002'),True)
    u=r*r
    v=R*R
    L=F('.577')+lb(h)+(h+3)/(h*h+4*h+2)
    A=((1+u)*F('.823')-2*(R if c>0 else r)*c)/(1-u)
    B=u/2+u*u/(8*(1-u))
    X=v/(1-v)*(L-u*(F('.694')-1/(2*(2+h+F('.004')))))
    Y=v*v/2*lb((1+2*h)/(1+h))
    check(X>0,'first harmonic')
    V=A+B-X-Y-(v*L/(1-v))**2
    check(V>0,'variance')
    w=deficit(h)-(V*tilt+av-F('.041'))*t/2
    out.append((w,i))
beyond=deficit(F('3.6'))-(av+F('1.432')**2*ex(F('2.57')*t,True))*t/2
print('Moderate margin, billionths',int(min(out)[0]*10**9),'at cell',min(out)[1])
print('Far margin, billionths',int(beyond*10**9))
check(min(beyond,min(out)[0])>F('.0001'),'positive heights')
# Local real correction.
rho=one/2-e/p
check(F('3.14')**1967*F('.12')**1000>1 and 2+F('1.015')/F('.88')<F('3.2'),'tails')
check(F('3.2')/p**2/ex(10*p*rho)*(2/rho**2+2*e/p/rho**3)<F('.024')**2,'clip error')
check(F('.785')<F('.887')**2 and F('.983')<F('.992')**2,'square roots')
check(((F('.887')+F('.992'))/2)**2-F('.422')**2<F('.840')**2,'projected k')
check((ex(10*e,True)-1+e)/2<F('.213'),'Lipschitz error')
check((F('.840')+F('.024'))**2<F('.885')**2*(1-F('.213')**2),'H')
check(ex(t*(F('1.027')/5)**2/2,True)<F('1.001'),'imaginary coefficient')
check((3+t+F('.432'))*ex(F('.216')*t,True)<F('3.5'),'Hessian upper')
check((2+t)*F('1.32')-F('.1')<F('2.6') and 2+t<F('2.036'),'Hessian lower')
check(F('2.27928')<F('1.51')**2,'Hessian norm')
check(ex(s*F('.64')/6,True)<F('1.12'),'B')
check(s*F('1.12')*4/6<F('.774'),'B difference')
check(F('1.12')*(4*(one/6-1/(3*(2+t)))+16*F('.16')/90)<F('.048'),'B derivative')
check((one/3-F('.64')/15)/s**3>F('.26'),'B convexity')
check(F('.922')*2/3-F('.048')+F('.154')>F('.720'),'linear deficit')
check(ex(F('.027')*t,True)*(1+3*t/2)*F('.027')**2*F('.70')<F('.001'),'positive log')
check(1+3*t/2<F('1.053'),'quadratic log')
loss=F('.719')*F('.774')+2*F('.468')*F('.048')-F('.984')*F('.26')+F('1.053')*F('2.601')+F('.001')-F('.720')
print('Pointwise second derivative loss, upper millionths',1+int(loss*10**6))
check(loss<F('2.37'),'curvature')
H=F('.885')*e
margin=F('.154')-F('1.185')*t-(1+t/2)*F('1.001')*(F('.0485')+22*H**2)-F('1.51')*H
print('Local margin, billionths',int(margin*10**9))
check(margin>F('.0001')*F('1.12'),'small heights')
