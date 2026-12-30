"""Exact tests of the exceptional three-qubit maximum and the small seeds."""
from fractions import Fraction as Q

def verify(ok):
    if not ok:
        raise ArithmeticError("comparison failed")

def residual(t):
    A = (1+t*t)**2*(1+(1-t)**2)
    B = 2*t*(1-t)*(1+t*t)
    DA = 4*t*(1+t*t)*(1+(1-t)**2)-2*(1+t*t)**2*(1-t)
    DB = 2*(1-2*t)*(1+t*t)+4*t*t*(1-t)
    return A,B,DA,DB

for t,sign in [(Q(0),1),(Q(1,2),1),(Q(2,5),-1)]:
    A,B,*_ = residual(t)
    verify(sign*(81*A-90*B-100)>0)
for v,sign in [(402658303612108,1),(402658303612109,-1)]:
    t = Q(v,10**15)
    A,B,DA,DB = residual(t)
    verify(DA>0 and DB>0)
    verify(sign*(A*DB**2-B*DA*DB-DA**2)>0)
    r2 = 3*DB**2/(4*DA**2)
    verify(Q(".785354893422080")**2 < r2 < Q(".785354893422089")**2)
print("Unique stationary maximum bracket passed.")

def seed(values,norm,target):
    n = len(values).bit_length()-1
    N = 1<<n
    verify(len(values)==N)
    # Complex numbers store exact small Gaussian integers throughout.
    for i,z in enumerate(values):
        w = values[N-1-i]
        verify((z*z.conjugate()+w*w.conjugate()).real*(N//2)==norm)
        verify((z.conjugate()*w).real==0)
    out = []
    for j in range(n):
        m = N>>(j+1)
        xy = 2*sum(z.conjugate()*values[i+m] for i,z in enumerate(values) if not i&m)
        zz = sum((-1 if i&m else 1)*(z*z.conjugate()).real for i,z in enumerate(values))
        out.append((int(xy.real),int(xy.imag),int(zz)))
    verify(out==target)
    print(n,"sites, squared denominator",norm,"Bloch numerators",out)
seed([2,1+1j,-1+1j,0],8,[(-4,4,4),(4,4,4)])
seed([1,1,-1j,1j],4,[(0,0,0)]*2)
seed([2,1+1j,1+1j,1+1j,1-1j,-1+1j,-1+1j,0],16,[(4,4,4)]*3)

# Phase polynomials from Pauwels et al., The Multiqubit Elegant Joint
# Measurement, arXiv:2509.01852v2, Appendix C, Examples 1 and 2.
def state(which):
    phase = []
    for z in range(16):
        a,b,c,d = [(z>>k)&1 for k in (3,2,1,0)]
        if which==1:
            f = a*c+a*d+b*c+3*c*d+a*b*d+a*c*d+b*c*d+3*a*b*c*d
        else:
            f = b*c+3*c*d+2*a*b*c+a*b*d+3*a*c*d+a*b*c*d
        phase.append((1,1j,-1,-1j)[f%4])
    result = []
    for z in range(16):
        i = (z^(z<<1))&14
        result.append(phase[i]+(-1)**(z&1)*phase[i+1])
    return result

first = state(1)
verify(first[0]==2 and first[1]==1+1j and first[2]==2j)
seed(first,32,[(4,4,4)]*4)
seed(state(2),32,[(12,-12,-12),(12,12,12),(12,-12,12),(12,12,12)])
