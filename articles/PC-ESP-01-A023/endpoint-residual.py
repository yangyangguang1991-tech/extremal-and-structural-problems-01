"""Standalone arithmetic for the A023 profile. Run with 64-bit Python 3.
Rounded Taylor coefficients are only a witness. A residual estimate covers
every true coefficient throughout each of the final parameter boxes.
"""
from fractions import Fraction as F

def check(ok, what):
    if not ok:
        raise ArithmeticError(what)

G = 10**136
N = 600
cut = F(1, 10**120)
rho = F(3, 5)
check(10*(N+3)*rho**(N+1)<cut,'tail')
check(1/(2*rho)+2/(16*17*rho**2)+1/(16*17*rho**3)<1,'contraction')

def a(q):
    # Both series end just before a positive term.
    s = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(224))
    return s, s+F(1,449*q**449)

p0,p1 = a(2)
p2,p3 = a(3)
pi_lo,pi_hi = 4*(p0+p2), 4*(p1+p3)
check(pi_hi-pi_lo < F(1,10**132),'angle accuracy')

def trial(C,D):
    # C/G and D/G are c and d. Use integer truncation at each step.
    K=C*C
    H=G**2
    w=[0,1*G]
    for n in range(1,N):
        num=(n*(n-1)*H-D*G)*w[-1]+K*((w[-3] if n>=2 else 0)-2*w[-2])
        w.append(num//(2*n*(n+1)*H))
    return w

def approx_slope(C,D):
    return sum(i*x for i,x in enumerate(trial(C,D)))

def locate(C):
    # No mathematical inference uses the signs of these rounded slopes.
    left,right=G*60//100,G*61//100
    while right-left>G//10**114:
        mid=(left+right)//2
        if approx_slope(C,mid)>0:
            left=mid
        else:
            right=mid
    return left-G//10**115,right+G//10**115

def enclosure(ca,cb,da,db):
    # Cases ca=cb or da=db are allowed.
    C,D=ca,da
    check(0<ca<=cb and cb**2<2*G**2 and 0<da<=db<G,'box')
    w=trial(C,D)
    check(max(map(abs,w))<=G,'rounded series')
    # Each rounded recurrence has defect below 1/G in its next
    # coefficient. Parameter variation costs eta/[2n(n+1)].
    eta=F(db-da,G)+3*F(cb*cb-ca*ca,G*G)
    err=F(4,G)+eta
    # With e0=e1=0, e2 <= 1/G+eta/4. For n>=2 the row sum
    # (n(n-1)+7)/(2n(n+1)) is <=3/4, since n^2+5n-14>=0.
    # Thus e_{n+1} <= err whenever the three preceding errors do.
    check(all(F(abs(w[n]),G)+err<4*rho**n for n in range(17)),'initial majorant')
    check(F(sum(abs(x) for x in w[2:]),G)+N*err+cut<1,'positivity')
    def band(v,width):
        return v-width-cut,v+width+cut
    S=band(F(sum(w),G),(N+1)*err)
    T=band(F(sum(i*x for i,x in enumerate(w)),G),N*(N+1)*err/2)
    U=band(sum(F(x,(i+1)*G) for i,x in enumerate(w)),(N+1)*err)
    check(S[0]>0 and U[0]>0,'normalization')
    K=2*U[0]/S[1],2*U[1]/S[0]
    return S,T,U,K

def digits(x,n=90):
    q=int(x*10**n)
    return str(q//10**n)+'.'+str(q%10**n).zfill(n)

# The first 100 decimals only locate a proposed bracket. The two strict
# tests below verify existence without assuming any decimal to be correct.
seed=int(F('1.3153545383079367640423792917213896429692980687232849431101565410956615410460476459480888411893771277')*G)
left,right=seed-G//10**99,seed+G//10**99
boxes=[]
for ix,C in enumerate((left,right)):
    lower,upper=locate(C)
    boxes.append((lower,upper))
    neg=enclosure(C,C,upper,upper)[1][1]
    pos=enclosure(C,C,lower,lower)[1][0]
    check(neg<0<pos,'derivative signs')
    A,B=enclosure(C,C,lower,upper)[3]
    c=F(C,G)
    gap=(2*pi_lo*F(lower,G)-c**3*B**2 if ix==0 else c**3*A**2-2*pi_hi*F(upper,G))
    check(gap>F(1,10**99),'spectral sign')
    print('Endpoint',ix+1,'positive eigenfunction bracket, derivative signs +/-, scalar sign','-' if ix==0 else '+')
da,db=boxes[1][0],boxes[0][1]
S,T,U,K=enclosure(left,right,da,db)
cl,ch=F(left,G),F(right,G)
dl,dh=F(da,G),F(db,G)
C0=1/(2*ch**4*U[1]**2),1/(2*cl**4*U[0]**2)
beta=(1+dl/ch**2)/6,(1+dh/cl**2)/6
for name,interval in [('c',(cl,ch)),('d',(dl,dh)),('K',K),('c0',C0),('beta',beta)]:
    x,y=interval
    check(x<y and digits(x)==digits(y),name)
    print(name,digits(x))
check(1/S[0]<2 and pi_hi/(2*cl*C0[0])<F('1.047'),'b and B')
check(F('1.315')<cl<ch<F('1.316') and F('0.60')<dl<dh<F('0.603'),'c and d')
check(F('1.1419')<C0[0]<C0[1]<F('1.14191') and beta[1]<F('.22474'),'profile constants')
