"""Exact checks of the triangular weights and the four-frequency interpolation."""
from fractions import Fraction as F
from math import gcd

def test():
    # Machin with a rigorous alternating remainder.
    def atan_inv(d,m):
        return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(m))
    lo=16*atan_inv(5,8)-4*atan_inv(239,3)
    hi=16*atan_inv(5,9)-4*atan_inv(239,4)
    assert lo**2>F(493,50) and hi<F(22,7)
    for h in range(1,257):
        L=h*(h+1)//2
        S=sum((h+1-t)*(t*t-1)for t in range(1,h+1))
        assert 6*S==L*((h+1)*(h+2)-6)
    print("Weighted moments",256)
    D=64
    polys=[]
    for i in range(-D,D+1):
        T=[1,i]
        for j in range(2,5):T.append(2*i*T[-1]-D**2*T[-2])
        assert T[2:]==[2*i*i-D*D,4*i**3-3*i*D**2,8*i**4-8*i*i*D*D+D**4]
        polys.append([D**(4-k)*T[k]for k in range(1,5)])
    m=10**8
    old=new=total=0
    for q in range(7,241):
        if gcd(q,6)>1:continue
        for r in range(2,(q+1)//2):
            if gcd(r,q)>1:continue
            co=[]
            ep=eq=0
            for t in range(1,5):
                res=t*r%q
                d=min(res,q-res)
                assert (t*r//q) in (0,1) and d>0
                f=t*(5-t)
                co.append(f*(-1)**(t*r//q)*(m//d))
                ep+=f*(1+(5*m*d+2*q*q-1)//(2*q*q))
                eq+=f*(1+(16*m*d+7*q*q-1)//(7*q*q))
            curv=sum(v*abs(a)for v,a in zip((0,4,24,80),co))
            gap=(curv+8*D**2-1)//(8*D**2)
            vals=[sum(x*y for x,y in zip(co,row))for row in polys]
            for s in (-1,1):
                G=max(0,-s*min(vals) if s==1 else -s*max(vals))
                base=gap+(G+D**4-1)//D**4
                x=(base+ep+9)//10
                y=(base+eq+9)//10
                assert x>=y
                old+=x
                new+=y
                total+=1
    print("Signed labels",total,"sum of old bounds",old,"sum of refined bounds",new)
if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions")
    test()
