"""Power-weight moments, centered Gamma ratios and two Lobatto grids.
This calculation uses python-flint 0.9.0. Run without -O.
"""
from flint import arb as B,ctx
from math import comb, factorial
ctx.prec=216
X,Y,M,L,K=175,168,56,13,21
H=10**20
one=B(1)
half=one/2
pi=B.pi()
G=B.const_euler()-half
def err(d):
    return 8*one*H/2**d
def grid(d):
    ct=[(B(j)/d).cos_pi() for j in range(2*d)]
    ct[0]=one
    ct[d]=-one
    return [[ct[(j*k)%(2*d)] for k in range(d+1)] for j in range(d+1)]
def halfends(row):
    return [row[0]/2]+row[1:-1]+[row[-1]/2]
def dot(u,v):
    return sum(a*b for a,b in zip(u,v))
def weights(p,table):
    # Integrate the derivative of s^(p+1)(1-s) T_k(2s-1).
    d=len(table)-1
    m=[one/(p+1),p/((p+1)*(p+2))]
    for k in range(1,d):
        m.append((2*p*m[-1]+(k-p-2)*m[-2])/(k+p+2))
    assert all(abs(t)<=1 for t in m)
    q=halfends(m)
    w=halfends([2*dot(q,row)/d for row in table])
    assert sum(abs(t) for t in w)<4
    assert abs(sum(w)-m[0])<B('1e-39')
    return w
def gamma_series(p):
    # z = t + (r-1)/2. Use even inverse powers of z.
    b=one/p
    shift=b-half
    a=[B(0)]
    for k in range(1,L+1):
        v=2*(p*b**(2*k+1)-2*half**(2*k+1))/(2*k+1)
        v-=sum(a[i]*comb(2*k,2*i-1)/4**(k-i) for i in range(1,k))
        a.append(v/(2*k))
    assert sum(abs(t)*(one*2/7)**(2*k) for k,t in enumerate(a))<1
    # Return to powers of 1/t, including -2 log(1+shift/t).
    u=[B(0)]
    for j in range(1,2*L+1):
        v=2*(-shift)**j/j
        for k in range(1,j//2+1):
            v+=a[k]*comb(j-1,2*k-1)*(-shift)**(j-2*k)
        u.append(v)
    f=[one]
    for j in range(1,2*L+1):
        f.append(sum(i*u[i]*f[j-i] for i in range(1,j+1))/j)
    return f
# The first discarded log-difference power is 2*L+3.
C=4*one*4**(2*L+3)/(1-4*one/M)*(one/M+one/(2*L+2))
assert C/M**(2*L+2)<1
# On |1/t|=1/4 the reconstructed exponential divided by
# (1+shift/t)^2 is bounded by e*(8/7)^2 < 4.
D=9*C/M+4*one*4**(2*L+1)/(1-4*one/M)
tail=D*(one/M+one/(2*L+2))/M**(2*L+2)
assert tail<B('1e-27')

sct=grid(Y)
pct=grid(X)
points=[]
for row in sct:
    s=(one+row[1])/2
    sinc=half if s==0 else (s/2).sin_pi()/(s*pi)
    pair=[]
    for x in [1+s/2,2-s/2]:
        pair.append((x,x.lgamma(),[B(j+2).zeta(M+x) for j in range(2*L+1)]))
    points.append((s,sinc.log(),pair))
def sample(p):
    if p==2:return B(0)
    r=2/p
    b=(one+r)/2
    base=2*b.lgamma()
    f=gamma_series(p)
    value=B(0)
    for wi,(s,ls,pair) in zip(weights(p,sct),points):
        core=2*b*(p*(base+b.log()-(b*(2-s)).lgamma()-(1+b*s).lgamma())).exp()
        out=B(0)
        for x,lg,zeta in pair:
            term=(p*(lg-(x+r).lgamma())).exp()
            for j in range(M):
                out+=term
                if j+1<M:
                    term*=(-p*(1+r/(x+j)).log()).exp()
            out+=dot(zeta,f)+B(0,tail)
        value+=wi*(core+(p*(base+ls)).exp()*out)
    return (value+B(0,err(Y)))*p/2*(1+G*(2-p))-1
samples=[]
for j,row in enumerate(pct):
    v=sample((3+row[1])/2)
    assert v.rad()<B('1e-26')
    samples.append(v)

samples=halfends(samples)
c=[2*dot(samples,row)/X+B(0,err(X)) for row in pct[:X]]
# T_k(1-2h) by its hypergeometric coefficients.
def coeff(k,l):
    top=(-4)**l*k*comb(k+l,2*l)
    assert top%(k+l)==0
    return top//(k+l)
d=K-2
powers=[sum(c[k]*coeff(k,l) for k in range(l,K+1)) for l in range(2,K+1)]
bern=[sum(powers[j]*comb(i,j)/comb(d,j) for j in range(i+1)) for i in range(d+1)]
remainder=2*sum(abs(c[k])*k**4 for k in range(K+1,X))+12*one*H*X**4/2**X
slope_error=2*sum(abs(c[k])*k**6 for k in range(K+1,X))+12*one*H*X**6/2**X
second_error=2*sum(abs(c[k])*k**8 for k in range(K+1,X))+12*one*H*X**8/2**X
# First omitted term bounds the remainder of the alternating series.
Si=sum((-1)**k*pi**(2*k+1)/((2*k+1)*factorial(2*k+1)) for k in range(40))
Si+=B(0,pi**81/(81*factorial(81)))
beta=1-(1+G)*Si/2
assert abs(samples[-1]*2+beta)<B('1e-25')
assert remainder<B('1e-15') and slope_error<B('1e-11') and second_error<B('1e-9')
assert all(x+remainder<-one/400 for x in bern)
assert all(d*(bern[i+1]-bern[i])-slope_error>B('0.00145') for i in range(d))
assert all(d*(d-1)*(bern[i+2]-2*bern[i+1]+bern[i])-second_error>B('0.0012')
           for i in range(d-1))
kappa=-beta-bern[0]+B(0,remainder)
assert B('0.0025321985964')<beta<B('0.0025321985966')
assert B('0.00236964113')<kappa<B('0.00236964115')
print("Lobatto degrees",X,Y)
print("Centered Gamma sum tail below 1e-27")
print("Bernstein bounds checked",len(bern),len(bern)-1,len(bern)-2)
print("Divided residual below -1/400")
print("First derivative above 0.00145")
print("Second derivative above 0.0012")
print("0.0025321985964 < beta < 0.0025321985966")
print("0.00236964113 < kappa < 0.00236964115")
