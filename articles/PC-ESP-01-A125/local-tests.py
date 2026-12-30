"""Test every displayed lower and upper endpoint by Newton sums and root isolation."""
from math import isqrt
from fractions import Fraction as Q
from pathlib import Path
import re
def require(ok):
    if not ok:raise ArithmeticError
def mm(a,b):
    c=list(zip(*b))
    return [[sum(x*y for x,y in zip(r,s))for s in c]for r in a]
def poly(a):
    # Characteristic coefficients via traces of positive powers.
    b=a
    tr=[0]
    coeff=[1]
    for j in range(1,len(a)+1):
        tr.append(sum(b[i][i]for i in range(len(a))))
        v=-sum(coeff[i]*tr[j-i]for i in range(j))
        require(v%j==0)
        coeff.append(v//j)
        if j<len(a):b=mm(b,a)
    return coeff
def isolate(a,unit):
    cc=poly(a)
    n=len(a)
    prec=1<<320
    coeff=[t*unit**(n-j)*prec**j for j,t in enumerate(cc)]
    def at(x):
        y=coeff[0]
        for t in coeff[1:]:y=y*x+t
        return y
    left=0
    sign=at(left)
    require(sign!=0)
    roots=[]
    for power in range(100,340):
        for r in range(16):
            right=(16+r)<<(power-4)
            f=at(right)
            require(f!=0)
            if f*sign<0:
                lo,hi=left,right
                while lo+1<hi:
                    mid=(lo+hi)//2
                    if at(mid)*sign<=0:hi=mid
                    else:lo=mid
                roots.append((Q(lo,prec),Q(hi,prec)))
            left,sign=right,f
    require(len(roots)==n)
    return roots
def root(x,d,i):
    m=10**52
    a=x.numerator**3*m**d//(x.denominator**3)
    y=isqrt(a)
    if d==4:y=isqrt(y)
    require(y**d<=a<(y+1)**d)
    return Q(y+i,m)
def compare(s,x,b,S,v,u,tests):
    R=[t[:]for t in S]
    for j,w in enumerate([-u]+b):R[j][j]+=w
    # A symmetric matrix with the coefficients of prod(t+lambda_i)
    # strictly positive has no nonpositive eigenvalue.
    for m in (S,R):require(all((-1)**j*c>0 for j,c in enumerate(poly(m))))
    ef=isolate(mm(S,R),u*u)
    eg=isolate(S,u)
    x=Q(x,u)
    b=[Q(t,u)for t in b]
    require(min([x,v]+b)>0)
    for level,count,base,l in tests:
        if level==0:require(count==2*(2*s-1))
        else:require(count==2*sum((s-1)**i for i in range(level+1)))
        for side in (0,1):
            def total(i):
                vals=[root(t,2,i)for t in b]
                r=sum(vals)
                if level==0:
                    return 1+vals[0],sum(vals[1:])+r*vals[0]
                return sum(r**j for j in range(level)),r**level
            j,h=total(side)
            N=root(x*(x+1),4,side)+j*sum(root(e[side],4,side)for e in ef)+h*root(v*(v+1),4,side)
            side2=1-side
            j,h=total(side2)
            D=root(x,2,side2)+j*sum(root(e[side2],2,side2)for e in eg)+h*root(v+1,2,side2)
            gap=N*N*base**3-D*D*(l+side)**3
            require(gap>0 if side==0 else gap<0)
        print(s,count,l)
u=10**8
compare(3,462800254,[567412,14020],[[u+7166096,3220198,33066],[3220198,1027060,-61596],[33066,-61596,30980]],Q(6931700,u),u,[(j,2*(2**(j+1)-1),10**12,l)for j,l in enumerate((1036437157669,1036437167450,1036437167454),1)])
table={4:(6560,1036437168060136997738),6:(195312,1036437168069718819163),7:(671846,1036437168069725882420),8:(1921600,1036437168069726153501),9:(4793490,1036437168069726168788)}
s0=(Path(__file__).parent/'code'/'lee-branch.py').read_text('utf8')
data={int(k):list(map(int,v.split())) for k,v in re.findall(r'(\d+):\s*list\(map\(int,"""(.*?)"""',s0,re.S)}
for s,(n,l) in table.items():
    vals=data[s]
    require(len(vals)==s+s*(s+1)//2)
    S=[[0]*s for _ in range(s)]
    entries=iter(vals[s:])
    for i in range(s):
        for j in range(i+1):S[i][j]=S[j][i]=next(entries)
    t=[(7,n,10**21,l)]
    if s==4:t.append((1,8,10**21,1036437158271599063047))
    if s==8:t.append((0,30,10**21,1036437168025829197061))
    compare(s,vals[0],vals[1:s],S,Q(69317,10**6),10**24,t)
