"""Exact polynomial certificate for the proposed constant 16/9."""
from fractions import Fraction as Q
from math import comb

def exp_upper(t):
    return 1+t+t*t/(2*(1-t/3))

def slack(k):
    A=32*k*k-18*k+18
    B=32*k*k-9*k+9
    x=Q(9*k*(k-1),A)
    u=Q(9*k*(k-1),2*B)
    z=Q(18*k,B)
    e2=Q(1,2)*u*u*(1-Q(2*(2*k-1),3*k*(k-1)))
    lhs=2*x+(1+x/2+Q(132,1000)*x*x)*(Q(8,3)*u+Q(513,1000)*u*u+z-(1-u/3)*e2)
    return (1-lhs)*A**2*B**3

def main():
    assert exp_upper(Q(5,32))<Q(117,100)
    assert exp_upper(Q(3,32))<Q(11,10)
    assert Q(1,8)/(1-Q(9,32)/6)<Q(132,1000)
    assert Q(1,18)/(1-Q(9,64)/9)<Q(57,1000)
    assert Q(4,9)+Q(57,1000)*(1+Q(4,3)*Q(9,64))<Q(513,1000)
    f=lambda k: Q(16,9)*k*k-Q(2,3)*(k-1)-Q(128,75)*k*(k-1)-Q(11,10)*k
    assert min(f(2),f(3)-f(2),f(4)-2*f(3)+f(2))>0
    print("Quadratic",f(2),f(3)-f(2),f(4)-2*f(3)+f(2))
    v=[slack(k)for k in range(2,32)]
    assert min(v)>0
    print("Minimum cleared slack at 2 through 31",min(v))
    v=[slack(k)for k in range(32,44)]
    co=[]
    for j in range(11):
        co.append(v[0])
        v=[b-a for a,b in zip(v,v[1:])]
    assert v==[0] and min(co)>0
    print("Forward differences at 32")
    for k,c in enumerate(co):print(k,c)
    for n in (0,1,2,13,100,10000):
        assert sum(a*comb(n,i) for i,a in enumerate(co))==slack(32+n)
if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions")
    main()
