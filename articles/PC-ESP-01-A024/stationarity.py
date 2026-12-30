"""Rational bounds for a stationary maximum. Python 3.10+ with assertions."""
from fractions import Fraction as Q
from math import isqrt
bands=[(1060,1100,145),(1100,1150,130),(1150,1200,109)]

def margins(a,b,i):
    lo,hi=Q(a,1000),Q(b,1000)
    L,H=Q(i,400),Q(i+1,400)
    e=H*H
    assert H<=Q(11,20)
    g=Q(1,3)-L*L/45+2*e*e/945
    K=Q(1,12)-e/45
    for j in range(4):
        K=Q(1,3)-e/45-(1-K*L)**2/4
    D=lo/(3*lo-e)
    U=D*e/lo
    assert 0<K<D and D*H<1 and g*e<lo
    T=U
    for j in range(4):
        T=min(T,max(U**2,e*((1+T+K*e/lo)*g-K)/(2*lo)))
    c=Q(37,100)
    r=2*c*Q(isqrt(int(T*10**18))+1,10**9)
    A=2*c*U/(1-r)
    assert 0<T<1 and r*r>4*c*c*T and 0<r<1 and 0<A<1
    J=T-T*T/(3*(1+T+U))
    assert 0<J<=T
    def value(d):
        v=d*e/lo
        u=1/(1+T+v+v*v/3)
        f=d*(u/(1+hi)-Q(1,2)+lo*u*u*v/(2*(1+hi)**2))
        b=(1+T+v)*g-d+d*max(0,U-T/(1+U))
        assert b>=0
        cost=b/(1-r*r)+d*d/(lo*(1-r*r)**2*(1-A*A/2))
        gain=c*d/(1+r*r/3+2*c*v)-c*c*cost/2
        assert gain>0
        debit=(J*(g-d/(1+T+U))+2*d*T/(1+T)**2)/4
        return f+(1/(hi+1)-Q(78,1000))*gain-debit+Q(51,10000)*L**2
    return min(value(K),value(D))

def main():
    assert Q(1,180)-Q(11,20)**2/945>Q(51,10000)
    assert (Q(7,2)+Q(78,1000))**2>Q(64,5)
    for a,b,y in bands:
        n=(400*Q(22,7)*Q(b,1000)*Q(y,1000)).__ceil__()
        v,i=min((margins(a,b,i),i)for i in range(n))
        assert v>0
        print(a,b,y,n,i,int(10**9*v))

if __name__=='__main__':
    main()
