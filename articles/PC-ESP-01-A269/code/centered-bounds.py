"""Exact certificate for the six-dimensional boundary area estimate."""
from fractions import Fraction as F
from math import comb, isqrt
from functools import lru_cache

def require(ok, key):
    if not ok:
        raise ArithmeticError(key)

def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            r[j+k]+=x*y
    return r

def beta(a,b,i,j):
    """B(a+i,b+j) / B(a,b) for nonnegative i, j >= -2."""
    r=F(1)
    for k in range(j,0):
        require(b+k>0, 'integrable')
        r*=(a+b+k)/(b+k)
    for k in range(j):
        r*=(b+k)/(a+b+k)
    for k in range(i):
        r*=(a+k)/(a+b+j+k)
    return r

def power_mean(a,b,p):
    """Lower bound on mean z^p for a Beta(a,b) variable, 0 < p < 1."""
    term=a/(a+b)
    result=term
    for j in range(96):
        term*=((1-p+j)/(1+j))*((b+j)/(a+b+1+j))
        result+=term
    return result

def fixed(x):
    return f'{(x*10**7).__floor__()}'

def monomial_verification(p,mass,W4,V4,Z4):
    # Re-expand from the stated Bernstein coefficients and differentiate in z.
    # Compute the shifted beta moments as ordinary moments after absorbing (1-z)^(-j).
    n=len(p)-1
    P=[sum((-1)**(i-j)*comb(n,j)*comb(n-j,i-j)*p[j] for j in range(i+1)) for i in range(n+1)]
    Q=[(2+12*i)*v-12*(i+1)*(P[i+1] if i<n else 0) for i,v in enumerate(P)]
    def conv(a,b):
        return [sum(a[i]*b[k-i] for i in range(max(0,k-len(b)+1),min(k+1,len(a))))
                for k in range(len(a)+len(b)-1)]
    def four(a,b):
        return conv(conv(a,b),conv(a,b))
    def moment(row,s):
        a,b=F(5,2),F(13,6)
        r=F(1)
        for k in range(s):
            r*=(a+k)/(b-1-k)
        t=F(0)
        for i,x in enumerate(row):
            t+=x*r
            r*=(a+s+i)/(a+b+i)
        return t
    W=four(P,P)
    require(moment(W,0)==mass,'ordinary mass')
    require(moment(four(P,Q),1)==W4,'ordinary quadratic')
    require(moment(four(Q,Q),2)==V4,'ordinary quartic')
    series=[F(1)]
    c=F(1)
    for j in range(1,97):
        c*=F(5*j-4,5*j)
        series.append(0)
        for k in range(j+1):
            series[k]+=c*comb(j,k)*(-1)**k
    require(moment(conv(W,[0]+series),0)==Z4,'ordinary power minorant')

@lru_cache(None)
def quartic(key):
    p=weights[key]
    require(min(p)>0,'coefficient')
    n=len(p)-1
    P=[comb(n,i)*v for i,v in enumerate(p)]
    Q=[comb(n,i)*(2*v-12*(n-i)*(p[min(i+1,n)]-v)) for i,v in enumerate(p)]
    P2=mul(P,P)
    Q2=mul(Q,Q)
    W=mul(P2,P2)
    a,b=F(5,2),F(13,6)
    def moment(row,shift):
        return sum(x*beta(a,b,i+shift,4*n-i-shift) for i,x in enumerate(row))
    mass=moment(W,0)
    J=moment(mul(Q2,Q2),2)/(81*mass)
    I=moment(mul(P2,Q2),1)/(9*mass)
    z=sum(x*beta(a,b,i,4*n-i)*power_mean(a+i,b+4*n-i,F(4,5))
          for i,x in enumerate(W))/mass
    monomial_verification(p,mass,I*9*mass,J*81*mass,z*mass)
    A=F('7.8924314')*F('1.74110112')*z
    B=F(14,5)*(F(5,3)-I)
    D=F(35,3)-J
    print(key,*(fixed(x) for x in (A,D,B)))
    return A,D,B

require(F('7.8924314')**5*27**5*1024**4<1280**5*77**4*4,'Sobolev')
require(F('1.74110112')**5<16,'four fifths')

def threshold(t):
    s=F(isqrt(t.numerator*10**24//t.denominator)+1,10**12)
    require(s*s>t,'square root')
    return F(7,60)*(1+s)**2*(1+2*t)

def check(rows,x,target):
    require(x**5<target,'area')
    print('Quartic coefficients A D B floored after multiplication by 10^7')
    l=F(0)
    for key,end,k in rows:
        u=F(end,1000)
        require(l<u<=1,'interval')
        A,D,B=quartic(key)
        L,T=quadratic(k)
        penalty=2*x*x*T
        slack=B-penalty*threshold(u)
        if k==-2:
            # Last interval uses M3 <= 1.
            require(B>=0,'gradient')
            slack=B
        def gap(t):
            return (x**5-16)/x+F(10,3)*x*x*L+A+D*t-penalty*(1 if k==-2 else t**3)
        print('interval',str(l),str(u),key,k,'slack and endpoint gaps times 10^7 floored',
              *(fixed(m) for m in (slack,gap(l),gap(u))))
        require(min(slack,gap(l),gap(u))>0,'lower bound')
        l=u
    require(l==1,'coverage')
    print('Certified for scale',x,'and area ratio below',target)

weights = {"R":[80809,77628,120343,99456,104444,100000],
           "S":[83433,96878,116745,100126,104998,100000],
           "W":[61063,66515,62506,103407,10,182693,32618,10,249568,29461,10,183109,163021,10,141778,120014,76768,115359,97698,101523,100000],
           "X":[61690,68156,62130,105324,10,187314,25323,2822,270123,10,10,229966,119016,10,173349,89303,93118,109832,98905,101353,100000],
           "Y":[62162,68057,63927,103453,10,198276,10,34858,252089,10,10,246946,100730,10,188739,73280,102220,106533,99674,101234,100000],
           "Z":[64975,67662,77292,76788,51164,156208,10,92130,205014,10,10,328469,10,18762,251011,10,145484,90728,103331,100691,100000]}

def quadratic(k):
    require(k in (-1,-2),'Aubin')
    beta0=F('1.3195079')
    require(beta0**5<4,'coefficient')
    return beta0,F(5,3)*(beta0-1)

check([('W',160,-1),('X',188,-1),('Y',210,-1),('Z',260,-1),('R',760,-1),
       ('S',1000,-2)],F('1.053549'),F('1.298'))
