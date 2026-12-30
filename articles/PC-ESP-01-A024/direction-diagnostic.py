"""Independent numerical diagnostic for the translated sinc trial. No saved values are read."""
from math import sin,cos,pi,log,sqrt,exp,expm1,sinh,fsum,log1p
if not __debug__: raise RuntimeError('Enable assertions.')
def diagnostic():
    for n,m in [(0,32768),(6,1024),(128,128)]:
        end={0:6,6:128,128:2048}[n]
        for j in range(n*m,end*m):
            x=(j+.5)/m
            t=pi*x
            k=sin(t)/t
            y=abs(k)
            psi=-2*x*x*k/(x*x-1)
            u=(1.055-y*y)/(t*t+.16)
            J=abs((cos(t)-k)/t)+min(.0068,.054/t)
            b=(sqrt(1+(J/y)**2/11)-1)/2
            f=J*J*(log1p(b)-b/2/(1+b))
            L=log(y)**2
            for i in (1,2,3):
                L+=min(0,log(y*y+.28**2*i*u/4))**2/4
            w=2/m
            yield (-w*k*psi*log(x),-w*k*psi*expm1(-.037*log(y))/.037,
                   w*psi*psi*y**(-.037),w*u*L/4,w*f)
z=[0.]*5
for row in diagnostic():
    for j,x in enumerate(row):
        z[j]+=x
for s,v in zip(('Moment','Signed direction','Quadratic weight','Quarter loss','Imaginary envelope'),z):
    print(s,'%.9f'%v)
assert z[0]>.4449 and z[1]>.4449 and z[2]<2.492 and z[3]<2.22 and z[4]<.04465
def D(h):
    return (fsum(h**i*(10 if i<5 else 9)/fac(i) for i in range(3,31)))/(120*expm1(h))
from math import factorial as fac
tau=37/963
A=.613+(2.65-2.7*.613)*tau/3
def test(k):
    h=k/250
    r=exp(-h/2)
    t=exp(-(h+.004)/2)
    c=.139 if k<430 else .038 if k<500 else -.044
    z=log(h)+.577+(h+3)/(h*h+4*h+2)
    M=((1+r*r)*.823-2*c*(r if c<0 else t))/(1-r*r)
    M+=r*r*(.5+r*r/(8*(1-r*r)))
    M-=(t*t*z/(1-t*t))**2
    M-=t*t/(1-t*t)*(z-r*r*(.694-.5/(h+2.004)))
    M-=t**4/2*log(1+h/(1+h))
    return D(h)+.0765*.037-tau/2*(A-.041+M*(2+exp(1.5*tau))/3)
gap,index=min((test(k),k)for k in range(400,900))
print('Moderate height',index,'%.9f'%gap)
assert gap>1.e-4
for i in range(1,401):
    a=i/1000
    assert D(4*a)*(1+2*(a-.001)**2/3)/a**2>(.17 if i<=280 else .154)
for coef,R in [(.17,2.601),(.154,2.22)]:
    h=.9*.037
    debt=(.47*.776+2*.473*.047-.982*.259+(1+tau/2)*R+.001-.721)
    residual=coef-tau*debt/2-1.513*h-(1+tau/2)*1.001*(.04465+22*h*h)
    print('Local margin','%.9f'%residual)
    assert residual>.000112
