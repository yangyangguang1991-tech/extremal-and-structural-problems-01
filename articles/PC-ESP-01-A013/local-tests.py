"""Real ball checks for the projection and the sinc bounds. Requires python-flint 0.9.0."""
from flint import arb as R, ctx
ctx.prec=112
pi=R.pi()
def check(c):
    if not c:raise ArithmeticError()
def sinc():
    # Midpoint Jensen bound with a different mesh and a longer integration range.
    p=R(21)/10
    q=p/(p-1)
    k0,N=64,224
    for i in range(19):
        a=R(i)/40
        h=pi/N
        w=a.sinh()**2
        z=R(0)
        sin2=[((j+R(1)/2)*h).sin()**2 for j in range(N)]
        for k in range(k0):
            err=h*h/(4*((k*pi)**2 if k else 1))
            z+=h*sum(((s+w)/(((j+R(1)/2)*h+pi*k)**2+a*a)+err)**(q/2) for j,s in enumerate(sin2))
        z+=(w+R(1)/2)**(q/2)*sum(((R(k0)+r)*pi)**(1-q) for r in [-R(1)/2,R(1)/2])/(2*(q-1))
        goal=(p*a).sinh()/(2*a) if i else p/2
        check(2*z/pi<(1-R(1)/4000)*goal**(q-1))
    print('Sinc nodes',i+1,'periods',k0,'cells per period',N,flush=True)
def project(X,I,J,n):
    # On each exponent interval the exponential of a linear function has
    # a tangent minorant at its midpoint. Sum these affine minorants before
    # choosing either of the two endpoints.
    x=R(X)/100
    e=(-x).exp()
    du=R(1)/36
    last=720
    vals=[x/2+ x/((i*du).exp()-1)for i in range(1,last+2)]
    table=[((R(i)+R(1)/2)*du,(vals[i-1]+vals[i])/2) for i in range(1,last+1)]
    step=1 if n==1 else 2
    for left in range(I,J,step):
        l=R(left)/3000
        r=R(min(left+step,J))/3000
        mid=(r+l)/2
        dl=(r-l)/2
        # Avoid losing the slowly decaying tail near alpha one.
        coeff=(pi*(l if left<1500 else r)).sin()/pi
        if left<1500<min(left+step,J):raise ArithmeticError()
        if n==1:
            rate=1-l
            b=sum((-rate*u-r*v).exp() for u,v in table)*du
            L=(last+1)*du
            a=(pi*rate).sin()/pi*(b+(-rate*L-r*vals[-1]).exp()/rate)
            check(a>0 and a*a>1-(1-e)**r)
            continue
        sums=[R(0)]*n
        derivs=[R(0)]*n
        for u,v in table:
            f=(-u+mid*(u-v)).exp()
            sums[0]+=f
            derivs[0]+=f*(u-v)
            if n==2:
                w=f*(-u).exp()
                sums[1]+=w
                derivs[1]+=w*(u-v)
        L=(last+1)*du
        b=R(0)
        for j,(f,t) in enumerate(zip(sums,derivs)):
            m=j+1-l
            tail=(-m*L-r*vals[-1]).exp()/m
            bound=coeff*(du*(f-dl*abs(t))+tail)
            check(bound>0)
            b+=bound**2
        check(b>1-(1-e)**r)
    print('Projection',I,J,X,n,flush=True)
def main():
    sinc()
    project(300,1000,2859,1)
    for X,l,r in [(330,500,750),(310,750,900),(294,900,960),(290,960,1000)]:
        project(X,l,r,2)
if __name__=='__main__':main()

def beta_tests():
    for x,s,l,r in [(330,420,500,750),(310,375,750,900),(294,355,900,960),(270,340,960,1000),(290,340,960,1000)]:
        X=R(x)/100
        w=R(s)/1000
        for k in [l,r]:
            a=R(k)/3000
            t=1/(1-a)
            b=pi.sqrt()*(t-R(1)/2).gamma()/t.gamma()
            z=((1+w)**2-(-a*X).exp()*(1-w)**2)*(b/(4*pi*w))**(1-a)
            check(z<(1-(-X).exp())**a*(R(501)/500 if x==290 else 1))
    check(R(6)**(-R(33)/17)/(R(33)/17)<R(16)/1000)
    s=R(34)/100
    e=(1+R('0.30')**2)/(1-R('0.30')**2)
    f=2*s*R('0.33')/(R('1.25')*(1-R('0.33')**2))
    check(2/pi*(e*(s/6-(s/6)**3/3)-f*(R(2)/36+R(2)/648))>R('0.035'))
    for z in [R(1)/2,R(3)/5]:
        check(R('.035')**z*R('.016')**(1-z)+R('.965')**z*R('.984')**(1-z)<R('.9985'))
    print('Beta-function endpoints',10,'and density gap verified')
if __name__=='__main__':beta_tests()
