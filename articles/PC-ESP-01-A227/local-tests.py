"""Full-interval endpoint computation using python-flint 0.9.0."""
from flint import arb, ctx
from fractions import Fraction as F
ctx.prec = 570
N = 540
rho = F(3,5)
pi = arb.pi()
scale = 10**100
seeds = [
    (13153545383079367640423792917213896429692980687232849431101565410956615410460476459480888411893771224,6028019066071623535136263075281386365827133308759626643404137885866432360117305926153554836110437671,-1),
    (13153545383079367640423792917213896429692980687232849431101565410956615410460476459480888411893771330,6028019066071623535136263075281386365827133308759626643404137885866432360117305926153554836110437444,1)]
# Rational bounds on both recurrences, valid from index 16 on.
n = 16
linear = 1/(2*rho)+2/(n*(n+1)*rho**2)+1/(n*(n+1)*rho**3)
assert linear+(6*rho+2)/(16*(n+1)*rho)<1
assert 16*(N+3)*rho**(N+1)/(1-rho)**2 < F(1,10**110)
tail = arb(0,arb('1e-110'))

def endpoint(c,d):
    k = c*c
    assert 0<k<2 and 0<d<1
    p = [arb(0),arb(1)]
    q = [arb(1),arb(0)]
    for n in range(1,N):
        def op(a):
            return (n*(n-1)-d)*a[n]+k*((a[n-2] if n>1 else 0)-2*a[n-1])
        p.append(op(p)/(2*n*(n+1)))
        rhs = d*(2*(2*n+1)*p[n+1]-(2*n-1)*p[n])/2
        q.append((op(q)+rhs)/(2*n*(n+1)))
    for j in range(17):
        assert abs(p[j])*5**j < 4*3**j
        assert abs(q[j])*5**j < 16*3**j
    assert sum(abs(z) for z in p[2:])+tail < 1
    S = sum(p)+tail
    U = sum(x/(i+1) for i,x in enumerate(p))+tail
    D = sum(i*x for i,x in enumerate(p))+tail
    result = c**3*(2*U/S)**2-2*pi*d
    return D,result,p,q,S,U

boxes = []
for a,b,e in seeds:
    x = arb(a)/scale
    lo,hi = (arb(b+j)/scale for j in (-6,6))
    assert endpoint(x,lo)[0]>0 and endpoint(x,hi)[0]<0
    y = lo.union(hi)
    assert e*endpoint(x,y)[1]>0
    boxes.append((x,y))

c,d = (z[0].union(z[1]) for z in zip(*boxes))
D,eq,p,q,S,U = endpoint(c,d)
assert abs(S)<2
K = 2*U/S
c0 = 1/(2*(c*c*U)**2)
beta = (c*c+d)/(6*c*c)
def report(label,z):
    b = z*10**90
    f = b.floor().unique_fmpz()
    assert f is not None
    print(label,'floor at scale 10^90',f)
for key,val in [('c',c),('d',d),('K',K),('limit',c0),('curvature',beta)]:
    report(key,val)
def inside(z,lower):
    assert 0 < z-arb(lower) < arb(10)**(-len(lower.split('.')[1]))
inside(c0,'1.141906025241765477340998633268404748378270268')
inside(beta,'0.224734779463564726158534815550227371289957271')

# At x=0 the odd solution vanishes. This determines the analytic coefficient
# without matching at an interior point. The logarithm here is log(t).
Q = sum(q)+tail
assert abs(Q)<48
A,L = [],[]
acc = arb(0)
for j in range(N+1):
    acc += S*q[j]-Q*p[j]
    A.append(acc)
    L.append(-S*d*p[j]/2)
# A is the series after removing the factor (1-t) from the analytic part.
R2,R3 = pi**2/6,arb(3).zeta()
inner = arb(0)
for n in range(N+1):
    aa = sum(A[j]*A[n-j] for j in range(n+1))
    al = sum(A[j]*L[n-j] for j in range(n+1))
    ll = sum(L[j]*L[n-j] for j in range(n+1))
    inner += aa/(n+1)-2*al*R2+2*ll*(R2-n*R3)
    R2 -= arb(1)/(n+1)**2
    R3 -= arb(1)/(n+1)**3
assert 4*340**2*(N+3)*rho**(N+1)/(1-rho)**2 < F(1,10**106)
inner += arb(0,arb('1e-106'))
J = 2*pi/c0
out = J-4*c*inner
correction = pi*pi*out/24
relative = correction/J
for key,val in [('inner integral',inner),('total mass',J),('outer mass',out),
                ('correction',correction),('relative',relative)]:
    report(key,val)
inside(correction,'0.593480613786250911018723908246')
inside(relative,'0.107859159902910540532239735345')
