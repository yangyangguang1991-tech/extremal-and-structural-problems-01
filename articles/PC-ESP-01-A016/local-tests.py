"""Rational control of the derivative and root estimates in the near-two proof."""
from fractions import Fraction as Q
from math import factorial
def check(x):
    if not x:raise ValueError("cutoff")
def upper_series(t,k):
    s=sum(t**(2*i)/factorial(2*i+1)for i in range(k))
    return s+t**(2*k)/factorial(2*k+1)/(1-t*t/Q((2*k+2)*(2*k+3)))
check(upper_series(Q(1,2),6)<Q(1043,1000))
check(96*Q(1043,1000)**2<105)
check((upper_series(Q(7,12),8)-1)/Q(7,12)**2<Q(1,5))
l=Q(49,45)
# If v=a^2 <=1/16, use -log(1-lv) <= lv/(1-lv) and exp(z)-1 <= z/(1-z).
check(Q(126,100)*l/(1-l/Q(16)-Q(126,100)*l/Q(16))<2)
check(2*Q(7,10)**2*3+12+2*Q(22,7)**2<50)
check(14*Q(22,7)**2/6<24)
check(4**6*24**7<22**10 and Q(14,3)**7<3**10)
check((Q(180*22+150*3,2))**5*6**3<6500**5)
tau=Q(1,62500000)
check(1>105*20000*tau)
check(16>105*10**4*tau)
check((Q(16,105)-10**4*tau)**5>6500**5*tau**3)
print("Dual exponent excess at the endpoint",tau)
print("Lower primal exponent",2-tau/(1+tau))
# The constants alone also work at a slightly larger excess.
lo,hi=0,10**6
while lo+1<hi:
    k=(lo+hi)//2
    x=Q(k,10**12)
    if (Q(16,105)-10**4*x)**5>6500**5*x**3 and 105*20000*x<1:lo=k
    else:hi=k
print("Largest passing excess in trillionths for these inequalities",lo)
