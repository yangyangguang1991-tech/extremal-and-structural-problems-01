"""Evaluate the complete beta moments in power coordinates. Requires python-flint 0.9.0."""
from flint import arb,ctx
from math import comb
ctx.prec=384
r=arb
def times(P,Q):
    v=[0]*(len(P)+len(Q)-1)
    for i,a in enumerate(P):
        for j,b in enumerate(Q):
            v[i+j]+=a*b
    return v
def beta(x,y):
    return x.gamma()*y.gamma()/(x+y).gamma()
def moment(A,x,y):
    b=beta(x,y)
    value=r(0)
    for j,v in enumerate(A):
        value+=v*b
        b*=(x+j)/(x+y+j)
    return value
x=r(5)/2
y=r(13)/6
C=1280*(77*r(2).sqrt()/1024)**(r(4)/5)/27
def data(w):
    d=len(w)-1
    P=[comb(d,j)*sum((-1)**(j-i)*comb(j,i)*w[i] for i in range(j+1)) for j in range(d+1)]
    q=[(2+12*j)*p-12*(j+1)*(P+[0])[j+1] for j,p in enumerate(P)]
    p2=times(P,P)
    p4=times(p2,p2)
    q2=times(q,q)
    mass=moment(p4,x,y)
    assert mass>0
    A=C*2**(r(4)/5)*moment(p4,x+r(4)/5,y)/mass
    D=r(35)/3-moment(times(q2,q2),x+2,y-2)/(81*mass)
    B=r(14)/5*(r(5)/3-moment(times(p2,q2),x+1,y-1)/(9*mass))
    return A,D,B
def L(k):
    if k==0:return r(1)
    return 2**(r(2)/5)*beta(x+2*k+r(2)/5,x)/beta(x+2*k,x)
def T(k):return r(20)*k*k/(9*(3+4*k))
def S(t):return 7*(1+t.sqrt())**2*(1+2*t)/60
def scaled(z):return int((z*10**9).floor().unique_fmpz())
def improved(t):
    return r(7)/60*(1+2*t**(r(5)/8)+3*t**(r(5)/4)+4*t**(r(15)/8)+2*t*t)
lists={"P":[70,64,116,101,100],"Q":[68785,73198,93160,112563,99394,100000],"R":[80809,77628,120343,99456,104444,100000],"S":[83433,96878,116745,100126,104998,100000]}
constants={k:data(p) for k,p in lists.items()}
def check(a,area,rows,sharper):
    trial=a
    a=r(a)
    assert a**5<r(area)
    prev=0
    margins=[]
    print('Trial',trial,'endpoint and gradient margins in billionths')
    for l,u,label,k,bound in rows:
        assert l==prev and l<u<=1000
        prev=u
        A,D,B=constants[label]
        end=r(u)/1000
        if k<0:
            ratio=r('1.3195079')
            assert ratio**5<4
            c=r(10)/3*a*a*(ratio-1)
        else:
            ratio=L(k)
            c=2*a*a*T(k)
        sl=B if k==-2 else B-c*(improved(end) if sharper else S(end))
        assert sl>0,(label,k,sl)
        row=[]
        for i in (l,u):
            v=r(i)/1000
            gap=(a**5-16)/a+r(10)/3*a**2*ratio+A+D*v-c*(1 if k==-2 else v**3)
            assert gap>r(bound)/10**6,(label,k,gap,bound)
            row.append(scaled(gap))
        margins.append(min(row))
        print(l,u,label,k,*row,scaled(sl))
    assert prev==1000
    print('Minimum endpoint margin',min(margins))
check('1.072648','1.42',[[0,180,"P",4,79800],[180,205,"Q",4,76100],[205,246,"Q",3,700],[246,340,"R",3,6980],[340,540,"S",2,30100],[540,700,"S",1,294700],[700,1000,"S",0,465800]],False)
check('1.07012','1.40334',[[0,167,"P",5,0],[167,192,"Q",5,0],[192,209,"Q",4,0],[209,211,"R",5,0],[211,242,"Q",4,0],[242,302,"R",4,0],[302,346,"R",3,0],[346,436,"S",3,0],[436,580,"S",2,0],[580,794,"S",1,0],[794,1000,"S",0,0]],True)
A,D,B=constants['P']
assert A>r('1.148')*C and B>0 and D>0
a=r('1.607')**(r(1)/5)
assert a**5+2*a**3*5/3+a*r('1.148')*C>16
print('Single-list test confirmed')
# A second calculation uses integer Bernstein products and rational truncation.
from fractions import Fraction as F
from math import isqrt
def fractions(coefficients):
    d=len(coefficients)-1
    P=[v*comb(d,i) for i,v in enumerate(coefficients)]
    Q=[(2*a-12*(d-i)*(b-a))*comb(d,i) for i,(a,b) in enumerate(zip(coefficients,coefficients[1:]+[0]))]
    # B(a+i,b+j)/B(a,b), with i>=0 and j>=-2
    def ratio(i,j):
        v=F(1)
        for h in range(i):v*=F(15+6*h,28+6*h)
        if j>=0:
            for h in range(j):v*=F(13+6*h,28+6*(h+i))
        else:
            for h in range(j,0):v*=F(28+6*(h+i),13+6*h)
        return v
    def average(L,k,extra=False):
        return sum(m*ratio(i+k,4*d-i-k)*(trunc(F(5,2)+i,F(13,6)+4*d-i,4) if extra else 1) for i,m in enumerate(L))
    p2=times(P,P)
    p4=times(p2,p2)
    q2=times(Q,Q)
    base=average(p4,0)
    A=F('7.8924314')*F('1.74110112')*average(p4,0,True)/base
    D=F(35,3)-average(times(q2,q2),2)/(81*base)
    B=F(14,5)*(F(5,3)-average(times(p2,q2),1)/(9*base))
    return A,D,B
def trunc(a,b,m):
    v=s=a/(a+b)
    for i in range(96):
        v*=F(5-m+5*i,5+5*i)*(b+i)/(a+b+1+i)
        s+=v
    return s
def root_up(t):
    a=10**14
    v=t*a**8
    result=F(isqrt(isqrt(isqrt(v.numerator//v.denominator)))+1,a)
    assert result**8>t
    return result
assert F('7.8924314')**5<(F(1280,27)**5)*F(77,1024)**4*4
assert F('1.74110112')**5<16 and F('1.3195079')**5<4
rational={i:fractions(w) for i,w in lists.items()}
def confirm(trial,area,rows,sharper):
    a=F(trial)
    assert a**5<F(area)
    endpoints=[]
    margins=[]
    for l,u,label,k,val in rows:
        A,D,B=rational[label]
        s=root_up(F(u,1000))
        K=F(7,60)*(1+2*s**5+3*s**10+4*s**15+2*s**16) if sharper else F(7,60)*(1+s**4)**2*(1+2*s**8)
        if k<0:
            v=F('1.3195079')
            c=F(10,3)*a*a*(v-1)
        else:
            v=F('1.3195079')*trunc(F(5,2)+2*k,F(5,2),2) if k else 1
            c=2*a*a*F(20*k*k,9*(3+4*k))
        m=B if k==-2 else B-c*K
        assert m>0
        margins.append(m)
        for z in (F(l,1000),F(u,1000)):
            gap=(a**5-16)/a+F(10,3)*a*a*v+A+D*z-c*(1 if k==-2 else z**3)
            assert gap>F(val,10**6),(trial,label,k,float(gap))
            endpoints.append(gap)
    print('Rational minimum endpoint and gradient margins in billionths',trial,int(min(endpoints)*10**9),int(min(margins)*10**9))
confirm('1.072648','1.42',[[0,180,"P",4,79800],[180,205,"Q",4,76100],[205,246,"Q",3,700],[246,340,"R",3,6980],[340,540,"S",2,30100],[540,700,"S",1,294700],[700,1000,"S",0,465800]],False)
confirm('1.07012','1.40334',[[0,167,"P",5,0],[167,192,"Q",5,0],[192,209,"Q",4,0],[209,211,"R",5,0],[211,242,"Q",4,0],[242,302,"R",4,0],[302,346,"R",3,0],[346,436,"S",3,0],[436,580,"S",2,0],[580,794,"S",1,0],[794,1000,"S",0,0]],True)
