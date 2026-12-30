"""Rational endpoint certificate for the small-height exclusion in Question 007.

The cells for each p-range have equal width in Y and use pi < 355/113.
All directed rounding uses integer arithmetic. Run with Python 3.10 or later.
"""
from fractions import Fraction as Q
from math import isqrt

def lower(x):
    return Q((10**10*x)//1, 10**10)

def upper(x):
    return -lower(-x)

def bound(l,P,L,H):
    e=H**2
    g=Q(1,3)-L**2/45+2*H**4/945
    U=l/(3*l-e)
    V=U*e/l
    assert U*H<1 and e*g<l and V<1 and H<Q(55,100)
    lo=Q(0)
    for i in range(7):
        lo=lower(Q(1,3)-e/45-(1-lo*L)**2/4)
        assert 0<lo<U
    # Solve the fixed point for the largest off-axis radius exactly:
    # X <= max(V^2, a + b X) implies X <= max(V^2, a/(1-b)).
    T=upper(max(V*V,e*((1+lo*e/l)*g-lo)/(2*l-e*g)))
    assert 0<T<1 and T>=V*V and 2*l*T>=e*((1+T+lo*e/l)*g-lo)
    c=Q(93,250)
    r=Q(1+isqrt((4*c*c*T*10**16)//1),10**8)
    assert r*r>=4*c*c*T and r<1
    A=2*c*V/(1-r)
    assert A<1
    res=[]
    for d in (lo,U):
        t=d*e/l
        B=(1+T+t)*g-d+d*max(0,V-T/(1+V))
        cost=(B/(1-r*r)+d*d/(l*(1-r*r)**2*(1-A*A/2)))
        gain=c*d/(1+r*r/3+2*c*t)-c*c*cost/2
        rem=((T-T*T/(3*(1+T+V)))*(g-d/(1+T+V))+2*d*T/(1+T)**2)/4
        v=1/(1+T+t+t*t/(3*(1+T)))
        val=d*(v/(1+P)-Q(1,2)+l*t*v*v/(2*(1+P)**2))
        margin=val+(1/(1+P)-Q(39,500))*gain-rem+Q(51,10000)*L*L
        assert margin>0 and gain>0, (float(margin),float(gain),float(L),float(d))
        res.append((lower(margin), lower(gain)))
    return tuple(min(v) for v in zip(*res))

def main():
    if not __debug__: raise RuntimeError("Leave assertions enabled")
    for a,b,y,count in [(1060,1100,145,257),(1100,1150,130,251),(1150,1200,109,211)]:
        l,P=Q(a,1000),Q(b,1000)
        h=Q(355,113)*P*Q(y,1000)/count
        cells=[bound(l,P,j*h,(j+1)*h) for j in range(count)]
        margins,gains=zip(*cells)
        print(a,b,y,count,margins.index(min(margins)),int(10**10*min(margins)),int(10**10*min(gains)))

if __name__=="__main__":
    main()
