"""Exact coefficient and diameter checks. Run with Python 3.10 or later."""
from math import prod

def poly(a):
    f=[1]
    for x in a:
        f=[u-x*v for u,v in zip([0]+f,f+[0])]
    return f

def check(a,b,d,c,equality=False):
    n=len(a)
    assert len(b)==n and set(a).isdisjoint(b)
    assert max(a+b)-min(a+b)==d
    f,g=poly(a),poly(b)
    assert f[1:]==g[1:] and abs(f[0]-g[0])==c and c>0
    if equality:
        assert c*4**(n-2)==(n-1)*prod(d-1-n+2*j for j in range(1,n))
    return n

def signs(a):
    return a+[-x for x in a]

from fractions import Fraction as Q

def run():
    l,v,s,q=3,1,2,1
    for _ in range(30):
        l,v=3*l+8*v,l+3*v
        assert l*l-8*v*v==1
        a=[(1+l)//2,(1-l)//2,-1+v,-1-v,1]
        check(a,[-x for x in a],l+1,4*v*v*(v*v-1),True)
        s,q=9*s+20*q,4*s+9*q
        assert s*s-5*q*q==-1
        d=4*q+1
        def integral(radii):
            assert all((d+r)%2==0 for r in radii)
            return [(d+r)//2 for r in signs(radii)]
        a=integral([4*q+1,s+q-2,s-q+2])
        b=integral([4*q-1,s+q+2,s-q-2])
        c=5*(4*q)*((4*q)**2-4)*((4*q)**2-16)//256
        check(a,b,d,c,True)
    print("Pell pairs",60)
    for t in range(3,200):
        check([0,t+1,2*t-1],[1,t-1,2*t],2*t,2*t*(t-1),True)
        check([1,t,3*t+3,4*t+2],[0,t+2,3*t+1,4*t+3],4*t+3,6*t*(t+1)*(2*t+1),True)
    print("cubic and quartic pairs",394)
    assert Q(1,3)+15-4-Q(35,6)*Q(5,2)==Q(-13,4)
    for m,tr,det,expected in [(8,4,2,Q(7,4)),(10,5,5,Q(131,20)),(12,4,1,Q(25,12))]:
        value=-Q(1,det)+Q(15,16-4*tr+det)-Q(m*m-1,12)
        assert value==expected
        print("m",m,"conjugate quotient",value)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    run()
