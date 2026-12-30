"""Two by two trace and determinant formula without an eigenvalue calculation."""
from fractions import Fraction as Q
from math import isqrt

scale=2**156
def i(x):return x,x
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    assert a[0]>=0 and b[0]>=0
    return a[0]*b[0],a[1]*b[1]
def sqrt(a):
    assert a[0]>=0
    lo=isqrt(int(a[0]*scale*scale))
    hi=isqrt(int(a[1]*scale*scale))+1
    return Q(lo,scale),Q(hi,scale)

def s32(v):
    return mul(v,sqrt(v))
def h32(tr,det):
    h=sqrt(det)
    return mul(sub(tr,h),sqrt(add(tr,add(h,h))))

def main():
    x,u,y,z,b,v=[Q(m,10**8)for m in (462801184,7164997,1004186,3210468,564455,6931700)]
    ds=(1+u)*y-z*z
    dr=u*(y+b)-z*z
    assert min(ds,dr)>0
    ts=1+u+y
    tr=(1+u)*u+2*z*z+y*(y+b)
    det=i(ds*dr)
    d0=h32(i(ts),i(ds))
    n0=h32(sqrt(add(i(tr),mul(i(2),sqrt(det)))),sqrt(det))
    mult=i(Q(1))
    numer=s32(sqrt(i(x*(x+1))))
    denom=s32(i(x))
    f=s32(i(b))
    top=s32(sqrt(i(v*(1+v))))
    bot=s32(i(1+v))
    previous=0
    for k,(l,h)in enumerate([(1036437086000,1036437087000),(1036437095868,1036437095869),
                            (1036437095872,1036437095873)],1):
        numer=add(numer,mul(mult,n0))
        denom=add(denom,mul(mult,d0))
        mult=mul(mult,f)
        nn=add(numer,mul(mult,top))
        dd=add(denom,mul(mult,bot))
        lc,hc=Q(l,10**12)**3,Q(h,10**12)**3
        lo,hi=(nn[0]/dd[1])**2,(nn[1]/dd[0])**2
        assert previous<=l and lc<lo<=hi<hc
        print(k,2*k+2,l,h,int((lo-lc)*10**18),int((hc-hi)*10**18))
        previous=h

if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions")
    main()
