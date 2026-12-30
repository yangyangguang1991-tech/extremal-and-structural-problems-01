"""Rational enclosures and comparison on the Boolean cube."""
from math import comb, factorial, isqrt
from fractions import Fraction as Q
def bracket(u):
    a=isqrt(u.numerator*10**40//u.denominator)
    return Q(a,10**20),Q(a+1,10**20)
for M,t,hi in [(3,4,383828505),(4,6,470818760)]:
    for k in (hi-1,hi):
        x=Q(k,10**8);z=2*x**M/factorial(M)
        l,u=bracket(z)
        assert t<l<u<t+1
        g=lambda b:x*t*(2*b-t-1)-M*z
        assert (g(u)<0 if k<hi else g(l)>0)
for a,m,hi in [(1,4,389041872),(2,6,481752817)]:
    f=lambda x:2*x**(2*a)*(x-m+a)**2-factorial(m)
    assert f(Q(hi-1,10**8))<0<f(Q(hi,10**8))
for m,j,hi in [(7,2,428790976),(8,3,510714757)]:
    t=[(x-m)*(x-j)*(x-j-1) for x in range(4)]
    co=[]
    while t:
        co.append(Q(t[0],factorial(len(co))))
        t=[b-a for a,b in zip(t,t[1:])]
    assert co==([-42,30,-9,1] if m==7 else [-96,54,-12,1])
    f=lambda x:sum(c*x**r for r,c in enumerate(co))
    assert f(Q(hi-1,10**8))<0<f(Q(hi,10**8))
print('Six open brackets and Poisson coefficients verified.')
num=0
for q in [2,3,5,7,11]:
    for n in range(1,21):
        for t in range(n+1):
            # Coefficients in product of (1+u(qx-1)).
            e=[1]
            for i in range(n):
                v=q*int(i<t)-1
                e=[x+v*y for x,y in zip(e+[0],[0]+e)]
            for j in range(n):
                lhs=(q*t-n-j*(q-2))*e[j]
                rhs=(j+1)*e[j+1]+((n-j+1)*(q-1)*e[j-1] if j else 0)
                assert lhs==rhs
                num+=1
print('Integer recurrence instances',num)
