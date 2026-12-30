"""Rational curvature and signed-increment bounds for Question 007.
Requires the integral bounds from the two integral programs and the analytic inputs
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
G=10**16
# A real trial direction. Positive lower sum for the logarithmic moment.
def logsmall(u):
    z=(u-1)*10**16//(u+1)
    z=int(z)
    v=z
    out=0
    for i in range(20):
        out+=2*v//(2*i+1)
        v=v*z*z//10**32
    return F(out,10**16)
def loglower(u):
    m=0
    while u>=2:
        u/=2
        m+=1
    return m*logsmall(2)+logsmall(u)
def moment():
    n=256
    lim=16
    lo=F('3.14159')
    hi=F('3.14160')
    values=[]
    for i in range(n):
        v=lo*min(i,n-i-1)/n
        y=sum((-1)**j*v**(2*j+1)/fac(2*j+1) for j in range(6))
        check(y>=0,'sine lower')
        values.append(y*y)
    total=0
    for i in range(lim*n):
        v=F(i+1,n)
        z=one/2 if v==1 else loglower(max(v,1/v))/abs(v*v-1)
        total+=(values[i%n]*z*G).__floor__()
    v=F(lim+1)
    lower=4/hi**2*(F(total,G*n)+(1+loglower(v))/(2*v))
    print('Trial direction, lower millionths',int(lower*10**6))
    check(lower>F('.4449'),'trial moment')
    # Integral of the weighted square at epsilon=1/4.
    check(2*hi<F('1.59')**4 and lo**7>F('7.40')**4,'powers')
    check(F(8,3)**2*2/F('7.40')*F('1.1')*F('.637')<F('1.35'),'tail')
    check(F(14,3)*F('1.59')+F('1.35')<F('8.78'),'weighted square')
    check(F('4.39')**37<F('1.246')**250 and F('1.1')**4*2**3>F(11,6)**4,'interpolation')
moment()
p=F('1.963')
e=2-p
t=e/(p-1)
s=1+t
check(t<F('.039'),'dual endpoint')
check(F('.423')+e*F('.891')<F('.456') and one+e*F('.456')<F('1.017'),'I and derivative')
check(F('.017')*s<F('.018') and F('.422')**2>F('.172')*F('1.017')**2,'N and square')
check(F('.422')>F('.399')*s*F('1.017') and F('.017')+F('.456')<=F('.473'),'slope')
check((1-F('2.7')*t)*(1+t)**3>=1,'inverse cube')
av=F('.613')+(F('2.65')-F('2.7')*F('.613'))*t/3
check(av<F('.626') and av-F('.982')*F('.399')**2<F('.470'),'averaged loss')
check((1-1/(1+(p*F('.4'))**2/6)**2)/((2+t)**2*s)>F('.041'),'opposite curvature')
gain=p*(F('.178')*F('.4449')-F('1.246')*F('.178')**2)/F('1.017')
check(gain>F('.0765'),'real gain')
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
    w+=F('.0765')*e
    out.append((w,i))
beyond=deficit(F('3.6'))-(av+F('1.432')**2*ex(F('2.57')*t,True))*t/2
print('Moderate margin, billionths',int(min(out)[0]*10**9),'at cell',min(out)[1])
print('Far margin, billionths',int(beyond*10**9))
check(min(beyond,min(out)[0])>F('.0001'),'positive heights')
rho=one/2-e/p
check(F('3.14')**1963*F('.12')**1000>1 and 2+F('1.017')/F('.88')<F('3.2'),'tails')
check(F('3.2')/p**2/ex(10*p*rho)*(2/rho**2+2*e/p/rho**3)<F('.025')**2,'clip error')
check(F('.785')<F('.887')**2 and F('.983')**213*13**2<F('1.005')**430,'interpolation')
check(((F('.887')+F('1.005'))/2)**2-F('.422')**2<F('.847')**2,'projected k')
check((ex(10*e,True)-1+e)/2<F('.243'),'Lipschitz error')
check((F('.847')+F('.025'))**2<F('.900')**2*(1-F('.243')**2),'H')
check(ex(t*(F('1.027')/5)**2/2,True)<F('1.001'),'imaginary coefficient')
check((3+t+F('.432'))*ex(F('.216')*t,True)<F('3.5'),'Hessian upper')
check((2+t)*F('1.32')-F('.1')<F('2.6') and 2+t<F('2.039'),'Hessian lower')
check(F('1.51')*2039/2036<F('1.513'),'Hessian norm')
check(ex(s*F('.64')/6,True)<F('1.12'),'B')
check(s*F('1.12')*4/6<F('.776'),'B difference')
check(F('1.12')*(4*(one/6-1/(3*(2+t)))+16*F('.16')/90)<F('.047'),'B derivative')
check((one/3-F('.64')/15)/s**3>F('.259'),'B convexity')
check(F('.922')*2/3-F('.047')+F('.154')>F('.721'),'linear deficit')
check(ex(F('.027')*t,True)*(1+3*t/2)*F('.027')**2*F('.70')<F('.001'),'positive log')
for i in range(1,401):
    a=F(i,1000)
    check((1+F(2,3)*(a-F('.001'))**2)*deficit(4*a)>(F('.170') if i<=280 else F('.154'))*a*a,'derivative')
H=F('.900')*e
for coef,bound in [('.170','2.601'),('.154','2.22')]:
    loss=F('.470')*F('.776')+2*F('.473')*F('.047')-F('.982')*F('.259')+(1+t/2)*F(bound)+F('.001')-F('.721')
    margin=F(coef)-loss*t/2-(1+t/2)*F('1.001')*(F('.04465')+22*H**2)-F('1.513')*H
    print('Averaged loss upper in millionths',1+int(loss*10**6),'local margin, billionths',int(margin*10**9))
    check(margin>F('.0001')*F('1.12'),'small heights')
