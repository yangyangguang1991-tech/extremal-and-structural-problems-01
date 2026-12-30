"""Generate all four relations directly by solving a reduced system over Q.
Requires python-flint 0.9.0. No certificate files are inputs.
"""
import sys
from collections import deque
from math import gcd,lcm
from flint import fmpz_mat
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(60000)

def make(n,d):
    w=2*d-1
    T=[[int(i==j) for i in range(w)] for j in range(w)]
    zero=[0]*w
    u0=[zero]+T[:d]
    v0=[zero]+T[d-1:]
    h=d+2
    u,v=deque(u0,maxlen=h),deque(v0,maxlen=h)
    for _ in range(d+1,n):
        # Relative to the next i, indices -d-1, -d, -d+1.
        a=[x+y-z for x,y,z in zip(u[-d],v[1-d],v[-d])]
        b=[x+y-z for x,y,z in zip(u[-1-d],v[-d],a)]
        u.append(a);v.append(b)
    mat=[];rhs=[]
    for i in range(1,d+1):
        # first equals third at labels 1,...,d
        mat.append([a+b-x-y for a,b,x,y in zip(u0[i],v0[i],u[i-d-1],v[i-d] if i<d else zero)])
        rhs.append([int(i==3)])
        if i!=d:
            mat.append([a+b-x-y for a,b,x,y in zip(u0[i],v0[i],u0[i-1],v[i-d-1])])
            rhs.append([int(i==2)])
    col=fmpz_mat(mat).solve(fmpz_mat(rhs))
    den=lcm(*(int(col[i,0].denominator) for i in range(w)))
    coeff=[int(col[i,0].numerator)*(den//int(col[i,0].denominator)) for i in range(w)]
    return [0]+coeff[:d],[0]+coeff[d-1:],den

def verify(n,d,digits,low,high,front,end):
    a,b,H=make(n,d)
    assert H>0 and a[1]+b[1] and gcd(H,a[1]+b[1])==1
    assert all(a[1:]) and all(b[1:])
    q=str(H)
    assert len(q)==digits and q.startswith(str(front)) and q.endswith(str(end))
    power=H*10**(6*(n-1))
    assert low**(n-1)<power<high**(n-1)
    # Three position sums, first versus second and third at every label.
    u={i:x for i,x in enumerate(a)}
    v={i:y for i,y in enumerate(b)}
    def compare(i):
        assert u[i]+v[i]+H*(i==0)==u[(i-1)%n]+v[(i-d-1)%n]+H*(i==2)==u[(i-d-1)%n]+v[(i-d)%n]+H*(i==3)
    for i in range(d+1,n):
        u[i]=u[i-d]+v[i-d+1]-v[i-d]
        v[i]=u[i-d-1]+v[i-d]-u[i]
        assert u[i] and v[i]
        compare(i)
        t=i-d-1
        if t>d:del u[t],v[t]
    for i in range(d+1):compare(i)
    print("n",n,"d",d,"digits",len(q),"ends",q[:16],q[-16:],"open interval in millionths",low,high)
small=[(6,1,5),(5,4,0),(4,5,6),(4,3,2),(1,4,6),(5,0,3),(6,2,1),(6,5,3),(1,6,5),(2,0,1),(0,4,2),(3,0,2),(6,3,4)]
rows=[[int(t[s]==i)-int(t[2]==i) for t in small] for s in range(2) for i in range(6)]
vec=[int(fmpz_mat([r[:j]+r[j+1:] for r in rows]).det())*(-1)**j for j in range(13)]
assert vec==[-14,-36,-76,35,31,-23,-7,17,-45,-7,-36,-6,-41]
assert [sum(x for x,t in zip(vec,small) if t[i]==2) for i in range(3)]==[-7]*3
assert gcd(7,76)==1 and 76>2**6 and 1381205**3<2634967*10**12
print("Seven-label minors verified")
verify(509,22,212,2604000,2604100,1418902777909971,5138505411602241)
verify(4099,33,1721,2629810,2629820,7101656523405323,8101917937746953)
verify(20011,67,8418,2634323,2634324,3865308381725481,9287934180921451)
verify(40009,83,16835,2634967,2634968,2375821095679525,9984713563116971)
