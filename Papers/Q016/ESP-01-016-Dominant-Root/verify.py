"""Exact arithmetic for the scalar inequalities and the separated factor."""
from fractions import Fraction as F
from math import comb, factorial

if not __debug__:raise RuntimeError("Enable assertions.")

def multiply(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return z

def subtract(a,b):
    return [(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]

for n in [5,6,7]:
    k=n-2
    r=F(n,4*k)
    gamma=F(1,2*n-3)
    D=1-sum((1+j*gamma)*r**j for j in range(1,k+1))
    U=F(3*n,2*n-4)*r**k
    assert D-U=={5:F(397,24192),6:F(13177,49152),7:F(133657463,352000000)}[n]
    assert D>U and r<F(1,2)
    print('degree',n,'lower',D,'upper',U,'gap',D-U)

# The shape bound after multiplication by 8(u^2+2) is strictly positive.
g=subtract(multiply([8],[4,-2,1]),multiply([5],[2,0,1]))
assert g==[22,-16,3] and g[2]>0 and 4*g[0]*g[2]-g[1]**2==8
assert F(5,8)-F(1,16)==F(9,16)
assert 2*(F(9,16)-F(1,2))/(1+F(9,32))==F(4,41)>F(1,12)
assert F(4,3)/16==F(1,12)
assert 16*(8-4)==2**6 and 2*(8-4)>(9-4)
print('quadratic coefficients',*g,'comparison',F(4,41)-F(1,12))

# Separate the contribution of an arbitrary distinguished value.
# Constant and linear coefficients in that value are checked independently.
tests=0
for n in range(4,101):
    m=n-1
    k=m-1
    for j in range(k+1):
        assert F(comb(k,j),comb(m,j))==F(m-j,m)
        assert F(comb(k,j),comb(m,j+1))==F(j+1,m)
        assert F(n*factorial(j)*factorial(m-j),factorial(m+1))==F(1,comb(m,j))
        tests+=1
print('coefficient checks',tests)

# Rational bounds on the radical for one thousand degrees, supplemental only.
from math import isqrt
for n in range(8,1008):
    k=n-2
    d=10**12
    lo=F(isqrt((n-4)*d*d),d)
    hi=lo+F(1,d)
    E=(1-1/hi)/2
    delta=1/(16*lo)
    r=n*E/(k*(1-delta))
    gamma=E/(n*(1-2*E)-1+E)
    assert r<F(1,2)
    assert 1-r/(1-r)-gamma*r/(1-r)**2>4/(41*lo)
    assert F(n,2**k)/(n/hi-1)<4/(41*hi)
    assert 16*(n-4)<=2**k
print('additional degree checks',1000)

# Sections 7 and 8. Clear the denominators at each small degree.
for n,thousandths in zip(range(8,12),(3,6,8,8)):
    r0=F(n*n*(n-3),2*(n-2)*(n*n-2))
    gap=1-2*r0-F(1,n+1)-F(n,2)*r0**(n-2)
    assert gap>F(thousandths,1000)
    print("degree",n,"lower gap in thousandths",gap.numerator*1000//gap.denominator)
assert 12**3<2**11 and 8**3<9*2**6 and 9**3<2*8**3
# Polynomial tests use ascending coefficients.
assert subtract([0,0,1],multiply([-2,1],[1,1]))==[2,1,0]
assert subtract(multiply([-2,1],[-1,1]),multiply([0,1],[-4,1]))==[2,1,0]
assert subtract([0,5],multiply([3],[5,1]))==[-15,2]
print("Both induction bases and polynomial comparisons passed.")

# Sections 9 through 11. The worst degree in the following rational
# inequalities is the initial degree. Monotonicity is proved in the text.
n=64
m=n-1
a=F(9,10)
s=F(3,8)
assert n*(1-s)/(a*m)<F(71,100)
assert F(71,100)**m<F(1,100)
assert n/(2*a*(n-2))<F(3,5)
assert n/a*F(3,5)**(n-2)<F(1,100)
assert F(n+1,n)*F(3,5)<1
assert F(1,2)-F(7,16)>F(3,n) and F(7,16)-F(1,n)>F(1,3)
assert F(7,16)/(F(7,16)-s)==7
assert (7+(F(m)-F(7*n,16))/a)/m<F(3,4)
B=F(3,4)
assert B**2+B/(m*(1-B)**2)<F(76,100)
assert F(76,100)+(1+B)/100<1
print('Half-mass bounds for small targets and the two product estimates passed.')
assert F(1,n)*3<2*F(11,20)-1
assert a*(1-s)/(3-a)<a-F(11,20)
assert F(1,2)+2*s-F(3,n)>1
L=F(1,2)-F(3,n)
H=F(1,2)+F(3,2*n)
assert L-F(3,8)>1/F(n) and F(1,4)-F(3,n)>1/F(n)
r=F(61,100)
b=F(21,1000)
assert (1+n*H/a)/m<r and F(1,4)/((L-F(1,4))*(m-2))<b
C=F(2*m,m-1)
# Lower bound on the two-factor expression, with sqrt(2) eliminated.
assert 1-2*r*r>0 and (1-2*r*r)**2>2*(F(4,25)+(C-2)*r*r)**2
total=sum(t*((1-b)**(-j-1)-1) for j,t in enumerate((1,2*r,C*r*r)))
assert total<F(13,100) and F(4,25)-total>F(1,100)
print('Two large critical points. Upper bound on the discarded terms:',total)
print('Both strict distances and the transition at degree 64 passed the scalar checks.')
