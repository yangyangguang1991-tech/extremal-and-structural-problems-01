"""An independent 64-node cosine rule with Arb balls and trigonometric basis evaluation."""
from flint import arb as R,ctx
ctx.prec=400
pi=R.pi()
q=[R(0)]+[R(x)/10**16 for x in [-191207240812142,32044305950242,-7765233132576,2436867823485,-923797127877,403674882329,-196792305766,104550393223,-59500569353,35811730358,-22574302680,14792249392,-10017060027,6977733358,-4981212511,3633158771,-2700721622,2041852685,-1567361669,1219790340,-961261257,766281906,-617370059,502330313,-412521577,341732992,-285441317,240312102,-203859437,174210550,-149940790,129956508,-113410989,99643456,-88134361,78472315,-70329399,63442583,-57599633,52628338,-48388222,44764147,-41661388,39001879,-36731442,34554655,-36491947,19781675]]
q[0]=pi/2-sum((-1)**k*y for k,y in enumerate(q))
m=list(range(1,98,2))
a=1+sum(y*j*(-1)**k for k,(y,j) in enumerate(zip(q,m)))
sigma=sum(q)
assert sum(abs(y)*j*(R(2*j)/25).exp() for y,j in zip(q,m))<R("1.9")
assert sum(abs(y)*j*j for y,j in zip(q[1:],m[1:]))<R("0.5")
e=[R((-1)**k)/j for k,j in enumerate(m)]
L=sum(y*(2*sum(e[:k])+e[k]) for k,y in enumerate(q))
g1=a-R(2).log()-sigma+2*L/pi
assert g1>0 and 2<a<3 and q[0]>1
def values(z):
    r,v=z.sin(),z.cos()
    u=pi/2-z
    Q=sum(y*(j*u).sin() for y,j in zip(q,m))/v
    S=sum(y*(j*u).cos() for y,j in zip(q,m))
    J=[((1+v)/r).log()/v]
    J.append(pi/2-r*J[0])
    for j in range(1,98):
        J.append((R(2*(-1)**(j//2))/j if j%2 else 0)-2*r*J[-1]-J[-2])
    I=sum(y*(J[j-1]-J[j+1]) for y,j in zip(q,m))
    g=a*r-((1+r)*r).log()-I/pi
    D=1-(v*Q).sin()/v*(1+r)*(S-a*r).exp()
    c=r*(g-g1).exp()*D
    return c,c*D
n=64
rule=[]
for j in range(n):
    b=(2*j+1)*pi/(2*n)
    rule.append((b.cos(),(1-2*sum((2*l*b).cos()/(4*l*l-1) for l in range(1,n//2)))*2/n))
assert all(w>0 for x,w in rule) and abs(sum(w for x,w in rule)-2)<R('1e-90')
C=W=R(0)
x=R(1)/10**10
for i in range(54):
    y=min(pi/2,2*x,x+R(1)/16)
    b,h=(x+y)/2,(y-x)/2
    assert h>0 and b>R('2.9')*h and h<1/R(31)
    for z,w in rule:
        v,t=values(b+z*h)
        C+=w*h*v
        W+=w*h*t
    x=y
assert abs(x-pi/2)<R('1e-80')
assert C.rad()<R('1e-24') and W.rad()<R('1e-24')
assert 4*pi*10**8/(3*4**(n-1))<R('1e-23')
u=R(0,R('1e-20'))
H=a*(sigma-a).exp()+a*(C+u)/pi
lo=1/H
hi=1/(H-a*(W+u)/pi)
assert R("1.14190602524176547")<lo<hi<R("1.14190602524176549")
print(a.str(25),g1.str(25),C.str(25),W.str(25),lo.str(25),hi.str(25))
