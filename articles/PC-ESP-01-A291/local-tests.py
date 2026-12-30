"""Sharp universal upper gap for the gamma threshold. Requires python-flint 0.9.0."""
from fractions import Fraction as F
from flint import arb,ctx
from math import factorial
ctx.prec = 166
c = F(61005779,10**8)

def value(t):
    return arb(t.numerator)/t.denominator

def lower(a,b):
    # Sum a lower bound on 1-G(b,a+c). Every omitted term is positive.
    p,x = value(b),value(a+c)
    h = (p+2).digamma()-x.log()
    v,acc = arb(1),arb(0)
    for k in range(1,251):
        v *= x/(p+k)
        acc += v*(k*h-1)
        if k>=8 and acc>arb('0.5000000001'):
            # Verify positivity from the next term onward by monotone factors.
            nxt = h+1/(p+k+1)
            if nxt*(k+1)>1:
                return acc
        h += 1/(p+k+1)
    return acc

def certify(a,b,depth=0):
    assert depth < 32
    result = lower(a,b)
    if result>arb('0.5000000001'):
        return (1,depth)
    m = (a+b)/2
    i,d = certify(a,m,depth+1)
    j,e = certify(m,b,depth+1)
    return i+j,max(d,e)

def ell(z):
    return 1-z*z.exp()*z.gamma_upper(0)
hi = F(61005780,10**8)
assert ell(value(c))>arb(1)/2>ell(value(hi))
lo40,hi40 = (arb(n)/10**40 for n in (6100577918348743540695089321672179583782,6100577918348743540695089321672179583783))
assert ell(lo40)>arb(1)/2>ell(hi40)
print("Sharp offset strictly between the stated 40-place rational endpoints")
assert arb('0.69')<arb(2).log()<arb('0.693148')
w = F(1,4096)
drift = F(5,12)*w
upper_L = F(693148,2000000)+F(31,100)*drift-(
        F(1,4)-(1-c)/2-drift)/2
lower_slope = (1-hi)/(2*hi)-F(25,18)*w
assert upper_L<lower_slope-F(1,10000)
print("Verified the endpoint root and the small-shape comparison")
count=0
for a,b in [(w,1),(1,4),(4,16),(16,64),(64,100)]:
    cnt,depth = certify(F(a),F(b))
    count += cnt
    print(a,b,cnt,depth)
print("Total intervals",count)
# Bound the second derivative for p>=100 using exact exponential moments.
def z(n,r):
    return sum(F(factorial(n+j)*(2 if r==2 and j==1 else 1),100**j)
               for j in range(r+1))

H=F(101,100)
q2=F(55,100)*(c*c*z(0,2)+H*H*z(2,2)/4)+F(37,100)*(c*z(1,1)+H*z(2,1)/3)
assert q2<F(6,5) and F(1,12)-c/6+q2/200<0
print("Large-shape second derivative bound",q2)
print("For shapes at least 1/4096, offset strictly below",c)

# Independent integer enclosures. No Arb functions enter this calculation.
from fractions import Fraction as F
from math import factorial
from functools import lru_cache
Z = 10**34
def down(r):
    return r.numerator*Z//r.denominator
def up(r):
    return -down(-r)
@lru_cache(None)
def basic_log(a):
    assert 1<=a<=2
    z=(a-1)/(a+1)
    v,u = z.numerator,z.denominator
    s,t = v,u
    low=0
    for j in range(50):
        low += 2*s*Z//((2*j+1)*t)
        s,t = s*v*v,t*u*u
    assert 3*Z<3**101
    return low,low+51

def log_pair(a):
    assert a>=1
    k=0
    while a>2:
        a/=2
        k+=1
    return tuple(v+k*w for v,w in zip(basic_log(a),basic_log(F(2))))

def psi_pair(p,x,N):
    r=p+N
    a,b=log_pair(r/x)
    a -= up(1/(2*r)+1/(12*r**2)+1/(6*r**3))
    b -= down(1/(2*r)+1/(12*(r+1)**2))
    n,d=p.numerator,p.denominator
    inv=sum((d*Z)//(n+d*j) for j in range(2,N))
    return a-inv-(N-2),b-inv

def integer_enclosure(p,x,N,limit):
    l,h=psi_pair(p,x,N)
    a=b=Z
    s=t=0
    n,d=p.numerator,p.denominator
    u,v=x.numerator*d,x.denominator
    for k in range(1,limit+1):
        den=v*(n+d*k)
        a = a*u//den
        b = (b*u+den-1)//den
        left,right=k*l-Z,k*h-Z
        s += min(a*left,b*left)
        t += max(a*right,b*right)
        l += (d*Z)//(n+d*(k+1))
        h += (d*Z)//(n+d*(k+1))+1
        if p>0 and (k+1)*l>Z and 2*s>Z*Z:
            return s,t,True
    return s,t,(limit+1)*l>Z

def integer_check(a,b,depth=0):
    assert depth<25
    s,t,pos = integer_enclosure(b,a+F(61005779,10**8),4096 if a<1 else 512,250)
    if pos and 2*s>Z*Z:
        return 1,depth
    h=(b-a)/3
    parts=[integer_check(a+j*h,a+(j+1)*h,depth+1) for j in range(3)]
    return sum(v[0] for v in parts),max(v[1] for v in parts)

if not __debug__:
    raise SystemExit("Enable Python assertions")
assert basic_log(F(2))[0]>69*Z//100
assert basic_log(F(2))[1]<693148*Z//1000000
v0=integer_enclosure(F(0),F(61005779,10**8),4096,70)
v1=integer_enclosure(F(0),F(61005780,10**8),4096,70)
assert v0[2] and v1[2]
assert F(v0[1],Z**2)+F(6*71**2,factorial(71))<F(1,2)
assert v1[0]*2>Z**2
print("Integer check of both endpoints passed")
print("Ternary intervals and maximum depth",*integer_check(F(1,4096),F(100)))
