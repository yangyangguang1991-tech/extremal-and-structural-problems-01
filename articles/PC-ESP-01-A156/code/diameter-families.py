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

def run():
    count=0
    for t in range(6,200):
        check([0,t+1,2*t-1],[1,t-1,2*t],2*t,2*t*(t-1),True)
        check([1,t,3*t+3,4*t+2],[0,t+2,3*t+1,4*t+3],4*t+3,6*t*(t+1)*(2*t+1),True)
        check(signs([t-5,2*t+4,3*t-1]),signs([t+5,2*t-4,3*t+1]),
              6*t+2,480*t*(t*t-1)*(t*t-9))
        count+=3
    u,v=3,2
    for _ in range(50):
        u,v=3*u+4*v,2*u+3*v
        a=[1+u,1-u,-2+v,-2-v,2]
        assert u*u-2*v*v==1
        check(a,[-t for t in a],2*(1+u),8*v*v*(v*v-4))
        count+=1
    print("coefficient checks",count)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    run()
