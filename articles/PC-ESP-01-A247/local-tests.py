"""Direct partial traces and a bracket by implicit differentiation."""
from fractions import Fraction as R
from itertools import product
def check(y,norm):
    N=len(y)
    assert sum((z.conjugate()*z).real for z in y)==norm
    for i,z in enumerate(y):
        u=y[N-1-i]
        assert (z.conjugate()*u).real==0
        assert N*(z.conjugate()*z+u.conjugate()*u)==2*norm
    ans=[]
    m=N//2
    while m:
        p=[(z,y[i+m])for i,z in enumerate(y) if not i&m]
        t=sum(v.conjugate()*w for v,w in p)
        a=[2*t.real,2*t.imag,sum((v.conjugate()*v-w.conjugate()*w).real for v,w in p)]
        assert all(int(s)==s for s in a)
        ans.append(tuple(map(int,a)))
        m//=2
    return ans
assert {abs(x)for v in check([2,1+1j,-1+1j,0],8)for x in v}=={4}
assert check([1,1,-1j,1j],4)==[(0,0,0)]*2
assert check([2,1+1j,1+1j,1+1j,1-1j,-1+1j,-1+1j,0],16)==[(4,4,4)]*3
def circuit(f):
    out=[0]*16
    for a,b,c,d in product([0,1],repeat=4):
        z=(1,1j,-1,-1j)[f(a,b,c,d)%4]
        for q in (0,1):
            word=8*(a^b^c^q)+4*(b^c^q)+2*(c^q)+q
            out[word]+=z*(-1)**(q*d)
    return out
u=circuit(lambda a,b,c,d:a*c+a*d+b*c+3*c*d+a*b*d+a*c*d+b*c*d+3*a*b*c*d)
v=circuit(lambda a,b,c,d:b*c+3*c*d+2*a*b*c+a*b*d+3*a*c*d+a*b*c*d)
assert u[:3]==[2,1+1j,2j] and check(u,32)==[(4,4,4)]*4
assert check(v,32)==[(12,-12,-12),(12,12,12),(12,-12,12),(12,12,12)]
print('Scaled spin triples',check(u,32),check(v,32))
def implicit(t):
    s=1+t*t;w=1-t
    A=s*s*(1+w*w);B=2*t*w*s
    At=4*t*s*(1+w*w)-2*w*s*s
    Bt=2*(w-t)*s+4*t*t*w
    return A,B,At,Bt
def Q(t,d):
    a,b,*_=implicit(t)
    return a*d*d-b*d-1
assert [Q(x,R(9,10))>0 for x in (0,R(2,5),R(1,2))]==[True,False,True]
def bound(i):
    t=R(i,10**15);a,b,at,bt=implicit(t)
    assert at>0 and bt>0
    return t,bt/at
lo,p=bound(402658303612108)
hi,q=bound(402658303612109)
assert Q(lo,p)>0 and Q(hi,q)<0
assert R(785354893422080,10**15)**2<3*q*q/4<3*p*p/4<R(785354893422089,10**15)**2
print('Stationary bracket',lo,hi)
print('Squared radius bounds verified.')
