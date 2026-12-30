"""Rational endpoint tests for the predecessor and both successors."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd, isqrt, lcm, prod
import json
if not __debug__:raise RuntimeError('Run with assertions enabled')
S=10**22
D=10**9
Z=1000*D
def ceil(a,b):return -(-a//b)
def upper(x):return ceil(x.numerator*S,x.denominator)
def primes(n):
    a=bytearray([1])*(n+1)
    for t in range(2,isqrt(n)+1):
        if a[t]:a[t*t::t]=bytes((n-t*t)//t+1)
    return [t for t in range(2,n+1) if a[t]]
ks=primes(1000000)
for P,K,f,g,mod,limit in [(1000000,5000,512,26,1,586136),(16000,300,26,18,1,887602),(10500,225,18,17,1,952472),(16000,300,26,11,15,736585)]:
    e=S
    for h in ks:
        if h>P:break
        if mod%h:e=ceil(e*h,h-1)
    assert Q(1,4)+Q(2*(f+20),K-7)+Q(e*K,S*P)<Q(limit,10**6)
    assert e*(P+K)<S*g*P

from fractions import Fraction as Q
from math import isqrt
def check(t):
    if not t:raise ValueError("certificate")
def root(r):
    z=isqrt((r.numerator<<160)//r.denominator)
    return Q(z+1,1<<80)
def show(v):return -(-1000000*v//1)
def tail(a,C,u,F,h=2,single=True):
    # h is the smallest numerator in the remaining dyadic tail.
    if a==0:return 0
    z=1-2*a/u
    check(z>0)
    cap=(F+C/(z*u))*a/z if single else 0
    return cap+2*a*(F+4*C/u)/(h-2*a/u)
def dyadic(a,u,j):
    if not a:return Q(3,4) if j else Q(1,2)
    r,t=2,0
    while True:
        v=Q(1,r if j else 2*r)-r*u*a
        if v<=0:return t
        if not j or r!=4:t+=v
        r*=2
def endpoint(q,f,j,a,A,old=False,even=False):
    if not j:
        u=Q(270 if old else 272,1000)
        v=3*u/4
        t=dyadic(a,u,0)+u
        if old:
            t+=2*a*(f+Q(25,8)/u)/(1-2*a/u)
            t+=Q(4,3)*a*(f+Q(214,100)/v)/(1-2*a/v)
        else:
            t+=tail(a,Q(25,32),u,f)
            t+=Q(2,3)*tail(a,Q(107,200),v,f,2 if even else 3,not even)
        e=Q(19,5)
        return t+max(e*root(Q(2,q)),Q(2,9)-u*(1-3*a)/2+e*root((1+3*A)/q))
    u=Q(21 if j==1 else 13,100)
    v=dyadic(a,u,j)+u*((1+a)/2 if j==1 else 1)+Q(5,4)*root(Q(2,q))+(Q(4,q) if j==1 else 0)
    return v+(2*a*(f+5/u)/(1-2*a/u) if old else tail(a,Q(5,4),u,f))
for n,b in [(128,6),(1449,8),(5793,10)]:
    check(sum(((1<<70)+i-1)//i for i in range(1,n+1))<b*(1<<70))
for u,N in [(Q(27,100),512),(Q(272,1000),392)]:
    for r in [5,7,9]:check(Q(2,3*r)<u*(1-Q(r,N))/2)
    check(Q(2,33)<u/4)
for q,f,g in [(4096,6,[984174,947461,995785]),(8192,8,[979970,946843,991661]),
              (2**20,10,[954823,936515,979083]),(2**24,17,[998364,963078,997216])]:
    for old in [True,False]:
        row=[]
        for j,n in enumerate([512,512,736] if old else [392,392,512]):
            A=Q(1,n)
            v=max(endpoint(q,f,j,x,A,old,e) for e in [True,False] for x in [Q(0),A])
            check(v<1)
            row.append(show(v))
        if old:check(all(a<=b for a,b in zip(row,g)))
        print('Original' if old else 'Extended',q,'ceilings in millionths',row)
def U(r):return Q(1,r)+Q(5*r,2*13**2)
for r,c in zip([2,3,4,5],[282,217,212,269]):
    t=2*U(min(2*r,13-2*r))
    z=min(U(r),t)
    check((t+z*z/(2*t))/3<Q(c,1000))
check(Q(1,3)+Q(1,4)+Q(1,5)+Q(314,1300)-Q(22,91)**3/6>1)
print("All checks passed")
