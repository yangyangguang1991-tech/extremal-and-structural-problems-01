"""Rational checks for the distinct height cutoffs and the local bounds in W023."""
from fractions import Fraction as F
from math import factorial

pi = F('3.1416')
pi_lo = F('3.14159')
def cap(t):
    z=t*t
    return (F(1,6)-F('.11237'))*z-(F(1,180)+F('2.58')/(4*F('2.63')**4))*z*z
def sec_loss(p):
    return pi**2/(8-pi**2*p**2)
def series_exp(x):
    return sum(x**i/factorial(i) for i in range(20))
def rounded(a,n,d):
    lo,hi = 0, 2*10**10
    while hi-lo>1:
        mid = (lo+hi)//2
        if F(mid,10**10)**d <= a**n:
            lo = mid
        else:
            hi = mid
    assert F(lo,10**10)**d<=a**n<F(hi,10**10)**d
    return F(lo,10**10),F(hi,10**10)
def global_tests():
    assert F(1,6)-F('.11237')-F('1.07')**2/180-F('2.58')*F('.08')/(F('2.63')**2*F('2.08'))>F(1,30)
    assert sec_loss(F(1,20)) < F('1.25') < F(49,30)
    assert F('1.13335')*(1+sec_loss(F(1,20))/400) < F('1.1419')
    assert F('1.0075')/(1-1/series_exp(F('2.14'))) < F('1.1419')
    assert F('1.316')*F('1.14191')*F(256,243) < F('1.6')
    assert F('1.316')*F('1.14191')*F(9,8)/F('1.118') < F('1.6')
    assert F(9,4)/(F('2.63')*F('.5')*F('1.118')) < F('1.6')
    assert F('1.6')*F('1.009')*(F('.347')**2/2+sec_loss(F(1,40))) < F('2.1')
    assert sec_loss(F(1,18)) < F('1.25')
    assert 2*pi_lo/F('1.1481785') > F('5.45')
    for P,c,m,u,v,r in ((F(1,8),'.98','.114','1.26','.239','.152'),
                         (F(1,6),'.965','.116','1.28','.241','.168')):
        c,m,u,v,r=map(F,(c,m,u,v,r))
        assert 1-pi**2*P**2/8>c
        assert pi**2/(8*c)<u and F('.27')*pi**2/(24*c)<m
        assert 2*v*v>m and m+u*v*P<r
    checks=[(F('.28'),F('2.1')/1600),(F('.28'),F('1.25')/324),
            (F('.28'),F('.152')/64),(F('.32'),F('.168')/36)]
    for t,b in checks:
        assert cap(t)>b and cap(F('1.07'))>b
    print("Global cutoffs. Smallest margin in billionths",min(cap(t)-b for t,b in checks)*10**9//1)
def local_tests():
    M,H=F('.92'),F('.28')
    assert 1/M-H>F('.8') and M*M*H*H<F('.067')
    z=F(5)
    for _ in range(3):
        m=(F('.25')+z*z/4+(F('.60')+3*M*M*H-F('.49'))*F('.04'))/(1-M*M*H*H)
        z=F('.021')+F('.073')*m
    assert m<F('.305') and z<F('.044')
    L=F('.25')+F('.044')**2/4+(3*M*M*H-F('.49'))*F('.04')+F('.067')*F('.305')/2
    assert L<F('.270')
    assert L/2+M*M/8*(F(1,9)+F('.067')/F('.866'))<F('.156')
    assert F(1,6)-H*H/180>F('.166')
    print("Local rectangle through exponent 1/8 checked.")
def exterior():
    l,P,H,M=F(1,8), F(1,6), F('.32'),F('.847')
    assert (1/(2*M)) < (1-l*F(8,11)*(1/(1+l)-F('.178')*(1+l/2)))**8
    def phi(A,w):return A*H*(1+w)*(1+A*H*H/(1-2*A*H*H))
    assert phi(M*M,(H/(1/M-H))**2)<F('.30')
    r2=(1/(M*M)-H*H)/(1+2*H*F('.30'))
    h=F('.28')
    assert r2>1 and phi(M*M,H*H/r2)<h
    e=M*M*H*H
    K=P*h
    z=2*(1+H)/(1-H)
    # The update is monotone. Check an upper chain with upward decimal rounding.
    def up(t):
        s=t*10**9
        return F(-(-s.numerator//s.denominator),10**9)
    for _ in range(5):
        m=up((F('.25')+z*z/4+(2*h+3*M*M*H-F('.5')+K/4)*K)/(1-e))
        z=up(2*H*M*K+H*H*M*m)
    assert m<F('.32') and z<F('.056')
    assert F('.25')+z*z/4+(3*M*M*H-F('.5')+K/4)*K+e*m/2<F('.274')
    assert (F(1,6)-H*H/180-F('.274')/2-P*M*M*(1+e/(1-2*e)))*H*H>-F('.011')
    a=F('.55')
    assert 2*a*(1-F('.011')-F('.32')*a*a/2*(F(1,3)+a*a/(10*(1-a*a))))>F('1.067')
    D=1-F('1.067')/F('5.55')
    A=F('.492')
    margins=[]
    for p in (l,P):
        n,d=p.numerator,p.denominator
        gap=rounded(1/M,n,d)[0]-F('.2')*rounded(a,n,d)[1]/(1+p)-D*rounded(1/(A*D),n,2*d)[1]
        margins.append(gap)
    assert min(margins)>F('.00025')
    assert phi(A,H*H)<F('.19')
    b=F('.559')
    assert pi_lo*F('.989')/F('5.55')>b
    K=P*F('.19')
    m=(b*(1-b)+F('.056')**2/4+(F('.38')+3*M*M*H-b)*K)/(1-e)
    z=2*H*M*K+H*H*M*F('.29')
    L=b*(1-b)+F('.045')**2/4+(3*M*M*H-b)*K+e*F('.29')/2
    assert m<F('.29') and z<F('.045') and L<F('.264')
    assert F('.132')+P*A*(P/(1+P)+A*H*H/(1-2*A*H*H))<F('.165')<F(1,6)-H*H/180
    print("Exterior restriction. Minimum endpoint margin in billionths",min(margins)*10**9//1)
if __name__=='__main__':
    global_tests()
    local_tests()
    exterior()
