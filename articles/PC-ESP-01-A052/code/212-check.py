"""Rational checks of 211 (5) and the scalar estimates of 212. No sampling."""
from fractions import Fraction as F
from itertools import zip_longest
import json
def add(*args):
    return [sum(row) for row in zip_longest(*args,fillvalue=0)]
def times(*args):
    ans=[1]
    for a in args:
        out=[0]*(len(ans)+len(a)-1)
        for i,x in enumerate(ans):
            for j,y in enumerate(a):
                out[i+j]+=x*y
        ans=out
    return ans
def scale(k,a):
    return [k*q for q in a]
def value(a,x):
    return sum(v*x**j for j,v in enumerate(a))
def positive(a):
    return len(a)==3 and a[2]>0 and a[1]**2<4*a[0]*a[2]
# Shift y=1+u throughout. Exact comparison for 211.
one=[1]
y=[1,1]
y2=times(y,y)
b=add([14],scale(8,y),y2)
d=scale(13,add([6],y2))
f=add(d,[-56])
g=add(times(d,f,f,f),scale(-256,times(y2,b,b,b)))
assert g==[786873,-482424,435516,3371032,4374494,2691736,1005996,220296,28305]
assert positive(g[:3]) and min(g[3:])>0
# Split the increasing and decreasing bounds on p at k=(18+11u)/50.
k=[F(18,50),F(11,50)]
cut=add(times(k,k,k,add([14],times(b,k))),scale(-1,y2))
assert min(cut)>0
# Endpoint of localization. All terms in the error bounds are increasing.
t=F(1,5)
w=F(501,500)
assert 1+46*t**6<=w**2
assert w*t<F(21,100) and 1-23*t**8>F(99,100)
assert 56*23*t**6+28*w**2+F(14,12)*w**4*t**2<29
assert 6-56*(w*t)**3>F(11,2)
assert 20*14*23*t**8<F(1,2)
assert 14>2*F(19,10)**2
assert w*(F(19,10)+t*(23*t**8+5*t**4))<F(191,100)
# Each coefficient below is a polynomial in t. A concave quadratic
# on [0,1/5] has minimum at an endpoint.
W=[0,w]
Z=[F(191,100),-2]
D=[14,0,-29]
WZ=times(W,Z)
ZZ=times(Z,Z)
K=add([14],scale(84,times(W,W)),scale(56,WZ))
P=add([14],times(b,k))
assert P==[F('22.28'),F('8.66'),F('2.56'),F('0.22')]
A=add(scale(7,D),scale(-1,K),scale(-8,WZ),scale(-P[0],ZZ))
B=add(scale(2,D),scale(-8,WZ),scale(-P[1],ZZ))
C=add(D,scale(-P[2]-3*P[3],ZZ))
# For y>=4 use p<=1 and expand in y-4.
A4=add(scale(22,D),scale(-1,K),scale(-32,WZ),scale(-76,ZZ))
B4=add(scale(8,D),scale(-8,WZ),scale(-16,ZZ))
C4=add(D,scale(-1,ZZ))
lower=[F('2.3'),F('-3.6'),F('2.25'),16,53,10]
rows=[]
for name,h,m in zip(('A','B','C','A4','B4','C4'),(A,B,C,A4,B4,C4),lower):
    assert len(h)==3 and h[2]<0
    assert min(h[0],value(h,t))>m
    rows.append(dict(name=name,poly=list(map(str,h)),endpoints=[str(h[0]),str(value(h,t))],bound=str(m)))
slack=F(1,12)
small=add(lower[:3],scale(-slack,[7,2,1]))
large=add(lower[3:],scale(-slack,[22,8,1]))
assert positive(small) and min(large)>0
assert (F(19,10)-2*t)**2/t**4==F(5625,4)
assert 1406<=F(5625,4)<1407
assert 62*t**4<=F(1,10)<63*t**4
print(json.dumps(dict(globalPolynomial=g,split=list(map(str,cut)),bounds=rows,
     slack=str(slack),small=list(map(str,small)),large=list(map(str,large)),rank=1407),indent=2))
