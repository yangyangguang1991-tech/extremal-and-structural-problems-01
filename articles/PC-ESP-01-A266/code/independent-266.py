"""Adaptive complex ball quadrature on the full interval."""
from flint import arb as R,acb as C,ctx
ctx.prec=145
for n,(c0,r0) in enumerate([(28907904,11863900),(36271656,18573700),(42170554,33568400),(47850741,63502600),(54182057,120141700),(61621523,223985200),(70443104,410735200)],4):
    c,r=R(c0)/10**7,R(r0)/10**7
    A=(R(n+1)/2).gamma()/(R.pi().sqrt()*(R(n)/2).gamma())
    def calc(j):
        def f(x,analytic):
            d,u,z=1-x*x,1+x*x,2*x
            w=(n-2)*z*z
            K=c*d**(n-1)+u**(n-3)*(w-d*d)
            return z**(n-1)*u**(n*(n-3)-1)*(w+d*d)*d**(j*(n-1))/K**(n-1+j)
        v=C.integral(f,0,1)
        assert v.imag.contains(0)
        return v.real*2*(n-1)**n*A
    B,D=calc(1),calc(0)
    print(n,B.str(19),D.str(19))
    assert B>0 and D>0 and B<r and r+(c-1)*B+D/(n-1)>2**(n-1)
