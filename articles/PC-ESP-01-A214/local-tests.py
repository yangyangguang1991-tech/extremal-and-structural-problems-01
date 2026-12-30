"""Independent quadrature with ball arithmetic. Python 3.11 and python-flint 0.9.0."""
from flint import arb,acb,ctx
ctx.prec=400
lo,k1,k2,y1,y2=map(arb,["2.73512413510472045520855936839347362945977460429106843944999838","0.9667391837582572284185645106340878451672226675269365483531022606354","0.9667391837582572284185645106340878451672226675269365483531022606554","1.1308966152526919368284582007961100437427542356026794814845501492345","1.1308966152526919368284582007961100437427542356026794814845501492745"])
def integral(g,a,b):
    z=acb.integral(g,acb(a),acb(b))
    assert z.imag.contains(0) and z.is_finite()
    return z.real
def encl(x,l,r):
    assert x>arb(l) and x<arb(r),x
pi=arb.pi()
A0=lo
for k,bounds in [(k1,[('-11.75','-11.74'),('0.78','0.79'),('-41','-17')]),(k2,[('-0.83','-0.82'),('11.69','11.70'),('17','41')])]:
    def rad(t,analytic):
        return (1-(k*t.sin())**2).sqrt(analytic=analytic)
    E=integral(rad,0,pi/2)
    K=integral(lambda z,a:1/rad(z,a),0,pi/2)
    b=K/2;a=k*b;X=a*a;Y=b*b
    A=b*(2*E-(1-k*k)*K)
    assert A0<A<lo+arb('1e-62');A0=A
    c=2*(X+Y)-A
    def D(t,analytic):
        return (c+4*t*t)/((X+t*t)*(Y+t*t)).sqrt(analytic=analytic)
    for y,ints in zip([y1,y2],bounds):
        G=integral(D,0,y)-pi
        encl(G*10**65,*ints)
        # Recover the same value directly from the Cauchy transform.
        def phase(t,analytic):
            return 1/(rad(t,analytic)*(y*y+X*t.sin()**2))
        direct=2*y*(X+y*y).sqrt()*(Y+y*y).sqrt()*integral(phase,0,pi/2)/b-2*pi
        encl(direct*10**65,*ints)
        assert direct.overlaps(G)
    def potential(y):
        u=(X+y*y).sqrt();w=(Y+y*y).sqrt()
        return A*(u/(Y-X).sqrt()).asinh()-2*u*w
    # Strictly decreasing in the positive height argument at fixed k.
    assert c>0
    encl(potential(y2)*10**65,*bounds[-1])
    encl(potential(y1)*10**65,*bounds[-1])
    print('Endpoint and quadrature tests passed',bounds)
print('Mass enclosed between the supplied truncation and its successor.')
