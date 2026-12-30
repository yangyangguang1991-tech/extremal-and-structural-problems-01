"""Floating diagnostic using a sum of shifted sinc functions. No decision is certified here."""
from math import pi, sin, cos, prod, fsum, exp

def values(bs,cosine):
    centers=[j+(0.5 if cosine else 1) for j in range(len(bs)+int(cosine))]
    weights={} if cosine else {0:1.}
    for x in centers:
        w=pi*x/2*(-1)**int(x) if cosine else (-1)**(int(x)+1)/2
        w*=prod(1-(x/b)**2 for b in bs)/prod(1-(x/c)**2 for c in centers if c!=x)
        weights[x]=weights[-x]=w
    return weights

def check(l,h,bs,cosine=False):
    weights=values(bs,cosine)
    def sinc(x):return sin(pi*x)/(pi*x) if x else 1.
    def value(x):
        return fsum(w*sinc(x-a) for a,w in weights.items())
    assert abs(value(0)-1)<2e-14
    # Midpoint rule in strips, followed by an absolute tail estimate.
    def direct(a,b,m):
        return fsum(abs(value(a+(j+0.5)/m))**h for j in range((b-a)*m))/m
    main=direct(0,8,4096)+direct(8,128,128)+direct(128,2048,24)
    N=2048
    # Each outer ratio decreases to its limiting value or increases towards it.
    if cosine:
        tail=((1/(4*N*N-1))*prod(((N/b)**2-1)/((N/(j+1.5))**2-1)
                                      for j,b in enumerate(bs)))**h*N/(2*h-1)
    else:
        tail=(prod(((j+1)/b)**2 for j,b in enumerate(bs))/(pi*N))**h*N/(h-1)
    gap=1-exp(-pi*l)-h*(main+tail)
    print(f"{l:.3f} {h:.3f} half-line cost {h*main:.8f} tail allowance {h*tail:.8f} gap {gap:.8f}")
    assert gap>0

if __name__=='__main__':
    check(1.06,1.30,[1.255,2.285,3.310],True)
    check(1.30,1.60,[1.10,2.11,3.115,4.12])
    check(1.60,1.80,[1.045])
    check(1.80,1.93,[])
    check(1.93,1.963,[])
