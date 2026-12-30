"""Directed rational checks for Question 007. Standard Python 3.10 or later."""
from fractions import Fraction as F
from math import factorial, isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("The checks require assertions.")
one = F(1)
pi_lo, pi_hi = F('3.14159'), F('3.14160')
BANDS = [(F(1,3),F(1,2),F('.0232')), (F(1,2),F('.6'),F('.031')),
         (F('.6'),F(2,3),F('.0367')), (F(2,3),F('.7'),F('.0395'))]
def cos_bound(x,n):
    assert 0 <= x <= pi_hi/2
    return sum((-x*x)**i/factorial(2*i) for i in range(n+1))
def power_bound(b,p):
    assert 0 <= b <= 2
    a,d=p.numerator,p.denominator
    scale=10**8
    z=(b**a*scale**d).__floor__()
    lo,hi=0,2*scale
    while hi-lo>1:
        m=(lo+hi)//2
        if m**d <= z:
            lo=m
        else:
            hi=m
    return F(hi,scale)
def angular(l,P,cap,N=1200):
    partial=F(0)
    best=F(0)
    for i in range(N):
        b=2*cos_bound(pi_lo*i/(2*N),8)
        p=P if b>=1 else l
        term=power_bound(b,p)*(1-cos_bound(P*pi_hi*(i+1)/(2*N),7))
        partial+=F((term*10**10).__ceil__(),10**10)
        best=max(best,partial/(i+1))
    x=F('.269')*best
    assert x-x**2/2+x**3/3 < cap
    print('Angular prefix',l,P,'excess at most', (x*10**6).__ceil__(),'millionths')

# Logarithms of rationals at least one. The fixed grid is used only
# inside this routine and the evaluation of the nonnegative integral.
S=10**13
def small_log(a,b):
    # 1 <= a/b <= 2.  At most 1/3 in the atanh expansion.
    assert b<=a<=2*b
    x=(a-b)*S//(a+b)
    u=x
    z=0
    for j in range(16):
        z+=u//(2*j+1)
        u=u*x*x//(S*S)
    return 2*z
LOG2=small_log(2,1)
def loglo(a,b):
    j=0
    while a>2*b:
        b*=2
        j+=1
    return small_log(a,b)+j*LOG2
def square_root(t):
    return isqrt((t*S*S).__floor__())
@lru_cache(None)
def radial(i):
    v=1-F(i,526)**2
    u=square_root(v)
    # A/2 <= v/2 + log(1+u) + .594 v^2/4.
    bound=(v/2+F('.594')*v*v/4)*S
    return u,bound.__ceil__()+loglo(S+u+1,S)+1000

def points(L,H):
    s0=square_root(1+(L/F('2.64'))**2)
    s1=square_root(1+(H/F('2.63'))**2)+1
    out=[0]
    for i in range(1,501):
        u,t=radial(i)
        out.append(max(0,loglo(s1+u,s1-u)//2-((2*S-s0)*t+S-1)//S))
    return out,s0
def Q(y):
    return (one/6-F('.11237'))*y*y-(one/180+F('2.58')/(4*F('2.63')**4))*y**4

def row(l,P,cap,L,H,d,s0,cache):
    e=H**2
    q=Q(L)
    # Radii are integer multiples of .005.
    def enlarge(j,c,b):
        for m in range(500,max(j,259),-2):
            v=F(d[m],S)
            if q+b*L*(c-F(j,400)*v)+l*v/2>cap and c>=F(j,400)*v:
                return m
        return j
    j=enlarge(0,0,0)
    assert j>=260,(L,l)
    K=F(0)
    for it in range(7):
        R=F(j,200)
        for index in range(120,79,-1):
            b=F(index,1000)
            if one/3-e/45>b+(1-b*L)**2/4+e**2*((one/3+b)/R)**2/4:
                K=max(K,b)
                break
        assert K>0
        if j not in cache:
            val=sum(d[i]*j*j//(j*j+i*i) for i in range(1,j+1))
            cache[j]=F(val,100*S)/pi_hi
        C=min(cache[j],1+F('4.26')*(F(s0,S)-1)-H)
        assert C>0
        excess=q+K*L*C-cap
        if excess>0:
            return 'cost',excess
        nxt=enlarge(j,C,K)
        if nxt==j or it==6:
            break
        j=nxt
    T=e/R**2
    B=e/(3*l-e)
    if L:
        B=min(B,(cap-q)*e/(l*L*C))
    assert B>=K*e/l
    def U(x):
        r=1/(1+T+x+x*x/3)
        return r/(1+P)-one/2+l*r*r*x/(2*(1+P)**2)
    assert U(B)>0
    diff=min(K*U(K*e/l),l*B/e*U(B))-(T+F('.021'))/12+F('.0049')*L*L
    assert diff>0,(str(l),str(L),float(diff),str(R),float(C),float(K))
    return 'product',diff

def main():
    assert F('1.316')**2/10 < F('.174')
    assert F('.390')+F('.037')-F('.008')<F('.420')
    assert F('.021')**2*48+F('.021')*12 > (33*F('.021')-3)**2/20
    assert one/180-F('.75')**2/945>F('.0049')
    assert Q(F('.75'))>0
    assert one/6-F('.11237')>2*F('.75')**2*(one/180+F('2.58')/(4*F('2.63')**4))
    exp_low=sum(F('1.5')**j/factorial(j) for j in range(20))
    exp_high=exp_low+2*F('1.5')**20/factorial(20)
    assert F('1.5')/(exp_low-1) < F('.44')
    assert F('.8')+F('.44')**2<1
    assert sum(F(2)**j/factorial(j) for j in range(6)) > 7
    assert 1+F(1,4)-F(5,8)>0 and F(1,4)-4<0
    hardy=F('1.1419')*(1-1/exp_low)*(1+F('2.25')/(exp_high-1)**2)
    assert hardy>F('1.051')
    print('Two coefficients at t=1.5, lower bound in millionths',int(hardy*10**6))
    assert sum(F('.0395')**j/factorial(j) for j in range(8))+2*F('.0395')**8/factorial(8) < F('1.041')
    for band in BANDS:
        angular(*band)
    results={'cost':[],'product':[]}
    for i in range(150):
        L,H=F(i,200),F(i+1,200)
        d,s0=points(L,H)
        cache={}
        for band in BANDS:
            k,v=row(*band,L,H,d,s0,cache)
            results[k].append(v)
    for k,a in results.items():
        print(k,len(a),'rectangles, lower margin in billionths',int(min(a)*10**9))
    assert sum(map(len,results.values()))==600
    print('All scalar comparisons passed.')
if __name__=='__main__':
    main()
