"""Exact scalar checks for the rank-eight comparison, Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,comb
planes=[A for A in combinations(range(8),4) if A[0]^A[1]^A[2]^A[3]==0]
assert len(planes)==14
for A in combinations(range(8),3):
    assert sum(set(A)<=set(B) for B in planes)==1
    for signs in product(range(2),repeat=3):
        assert sum(tuple(int(i in B) for i in A)==signs for B in planes)==(1 if len(set(signs))==1 else 2)
print("All 448 triple occupancies agree.")
for x,num,den in [
    ([20]+[8]*5+[5,2],20210489335,44960303143),
    ([36]+[12]*5+[4,1],6919701889537,17082424681921),
    ([18,12]+[10]*5+[1],56328957305,97960862169),
    ([72,64]+[8]*5+[1],7358843871903745,8497005096998401),
    ([9,6]+[3]*5+[1],343982053,705911761)]:
    total=sum(v*v for v in x)
    p=7*sum(t**4 for t in x)**2-6*sum(t**8 for t in x)+1344*prod(x)
    p+=168*sum(prod(x[i]**2 for i in A) for A in planes)
    direct=sum(sum((-1)**((j&z).bit_count())*x[j]*x[j^u] for j in range(8))**4 for u,z in product(range(8),repeat=2))
    assert direct==8*p and F(p,total**4)==F(num,den)
    print(x,F(p,total**4))
for l,h,row in [(0,2,[307200,378880,411648,405504,360448,276480,190080]),
                (2,3,[190080,146880,103072,63216,34152,26140,54570]),
                (3,4,[54570,83000,147872,264576,453632,742400,1167360])]:
    for k in range(7):
        y=F(k,6)
        x=(l+(h-l)*y)/4
        v=sum(row[j]*comb(6,j)*y**j*(1-y)**(6-j) for j in range(7))
        assert v==15*4**6*(5+14*x-38*x*x+38*x**6)
print("Bernstein identity on all three subintervals verified by degree.")

# Expand directly in monomials with rational coefficients.
class P:
    def __init__(self,x):
        self.d=x if isinstance(x,dict) else {(0,0,0):F(x)}
    def __add__(self,b):
        b=b if isinstance(b,P) else P(b)
        z=self.d.copy()
        for k,x in b.d.items(): z[k]=z.get(k,0)+x
        return P({k:x for k,x in z.items() if x})
    __radd__=__add__
    def __neg__(self): return P({k:-x for k,x in self.d.items()})
    def __sub__(self,y): return self+(-y)
    def __rsub__(self,y): return -self+y
    def __mul__(self,b):
        b=b if isinstance(b,P) else P(b)
        z={}
        for k,x in self.d.items():
            for l,y in b.d.items():
                p=tuple(a+c for a,c in zip(k,l))
                z[p]=z.get(p,0)+x*y
        return P({k:x for k,x in z.items() if x})
    __rmul__=__mul__
    def __pow__(self,n):
        assert type(n)==int and n>=0
        return prod([self]*n,start=P(1))
I=range(3)
V=[P({tuple(int(i==j) for j in I):F(1)}) for i in I]
grid=list(product(I,repeat=3))
pairs=list(combinations(I,2))

def loss(r,low,theta):
    # Keep the four sectors in the square separate. The comparison
    # uses the lower budgets for the constant, point and pair losses.
    a,b,c=r
    v=[prod(r[j] for j in I if j!=i) for i in I]
    Q=prod(r)
    k=[F(1) if i==low else F(1,2) for i in I]
    m=[x+1 for x in k]
    base=4*Q*Q+sum(k[i]*r[i]*(4*Q+r[i]) for i in I)
    cp=base-(2*a*b+b*c+4*c*Q if theta else 0)
    cs=4*Q*sum(m[i]*v[i] for i in I)
    ss=sum(max(m[i],m[j])*v[i]*v[j] for i,j in product(I,repeat=2))
    sp=2*sum(v)*sum(k[i]*r[i] for i in I)
    bt=-4*Q-2*sum(v)
    yy=2*Q*Q+sum(m[i]*v[i]*(v[i]+2*Q) for i in I)
    yy+=sum(k[i]*r[i]**2*prod(1+2*r[j] for j in I if j!=i) for i in I)
    yy-=prod(1+2*x for x in r)
    return cp+cs+ss+sp+bt+F(3,4)*yy

def triple(r,E,p,theta):
    z=E+2*sum((E-x)*y for x,y in zip(p,r))
    if not theta:
        z+=sum(r[i]*r[j]*(E-p[i]-p[j] if i!=j else E+1-p[i]) for i,j in product(I,repeat=2))
    return z

def checkdegree(p):
    assert all(max(k)<=2 and x.denominator>0 for k,x in p.d.items())

def upperbranch():
    r=[1+V[0],1+V[1],V[2]]
    for j in I:
        for q in [(3,0,0),(F(3,2),)*3]:
            p=loss(r,j,True)+triple(r,F(2),q,True)
            checkdegree(p)
            assert min(p.d.values())>=0 and p.d[(0,0,0)]>F(1,2100)
    print("All 162 shifted coefficients nonnegative with positive constants.")

def outer():
    for k,q in enumerate([(3,0,0),(F(3,2),)*3,(3,0,0)]):
        a,b,c=r=[F(8,3)+V[0],(F(2,3) if k<2 else F(0))+V[1],V[2]]
        p=loss(r,None,k<2)+triple(r,F(2),q,k<2)
        if k==2: p+=F(5,12)*(a*a-2*a*(b+c))
        checkdegree(p)
        if k<2: assert min(p.d.get(x,0) for x in grid)>=F(21,8)
        else:
            assert p.d[0,0,0]==F(119,108)
            assert p.d[0,1,0]==p.d[0,0,1]==-F(107,18)
            assert p.d[0,2,0]==p.d[0,0,2]==F(653,24)
            assert sum(x<0 for x in p.d.values())==2
    print("All 81 outer coefficients checked by direct multiplication.")
upperbranch()
outer()

# Convert the monomials to Bernstein controls without point evaluation.
from math import lcm
def net(p):
    checkdegree(p)
    return [sum((value*4**e[0]*prod(F(comb(k[i],e[i]),comb(2,e[i])) for i in I)
                 for e,value in p.d.items()),F(0)) for k in grid]
def third(row,axis,k):
    # Coefficients on [k/3,(k+1)/3], multiplied by nine.
    out=[0]*27
    j=3**(2-axis)
    for i,idx in enumerate(grid):
        if idx[axis]: continue
        a,b,c=row[i],row[i+j],row[i+2*j]
        def blossom(x,y):
            return (3-x)*(3-y)*a+((3-x)*y+x*(3-y))*b+x*y*c
        out[i],out[i+j],out[i+2*j]=blossom(k,k),blossom(k,k+1),blossom(k+1,k+1)
    return out

def data(mark,t,restricted):
    E=max(4-11*t,3-3*t)
    m=13*E/4 if t<=F(1,12) else 1/t-2
    d=1+E
    if restricted:
        v,w=[j for j in I if j!=mark]
        u=(1-t)*(1/t-2)
        assert 2*u<=d
        points=[tuple((d-x if j==v else x) for j in I) for x in (0,u)]
    else: points=[(d,0,0),(d/2,)*3]
    a,b,c=V
    costs=[loss(V,mark,False)+triple(V,E,p,False) for p in points]
    U=[2*b*c-c*c,2*b*c-F(1,2)*(a-b-c)**2]
    polys=[z-m*y for z in costs for y in U]
    if not restricted: polys.append(costs[0]+(1-t/2)*F(1,2)*(a*a-2*a*(b+c)))
    nets=[net(p) for p in polys]
    scale=lcm(*(x.denominator for row in nets for x in row))
    return [[int(x*scale) for x in row] for row in nets],scale

def endpoint(mark,t,restricted):
    nets,scale=data(mark,t,restricted)
    v,w=[j for j in I if j!=mark]
    todo=[([F(0)]*3,[F(4),F(1),F(1)],nets,scale,0)]
    leaves=empty=depth=used=extra=0
    margin=None
    while todo:
        lo,hi,rows,d,k=todo.pop()
        depth=max(depth,k)
        if any(lo[j]>hi[i] for i,j in pairs):
            empty+=1
            continue
        x,y=lo[v],hi[w]
        gain=F(0)
        if t and x>y:
            gain=t*(1+lo[mark])**2*(x-y)**4*(x+y+2*x*y)**4/(64*(x*y)**6)
        raw=min(map(min,rows[:4]))
        use_extra=not restricted and lo[0]>=2*(hi[1]+hi[2]) and min(rows[-1])>raw
        if use_extra: raw=min(rows[-1])
        gap=F(raw,d)+gain
        if gap>0:
            leaves+=1
            extra+=int(use_extra)
            used+=int(raw<=0)
            margin=gap if margin is None else min(gap,margin)
            continue
        assert k<50,(mark,t,lo,hi)
        axis=max(I,key=lambda i:(hi[i]-lo[i])*[2,3,4][i])
        unit=(hi[axis]-lo[axis])/3
        for s in I:
            left,right=lo.copy(),hi.copy()
            left[axis]+=unit*s
            right[axis]=left[axis]+unit
            todo.append((left,right,[third(row,axis,s) for row in rows],d*9,k+1))
    assert (leaves+empty)%2==1 and margin>F(1,2100)
    return leaves,empty,depth,used,extra,margin

results=[]
for mark in I:
    for t,limited in [(F(0),False),(F(1,12),False),(F(1,8),False),(F(1,4),False),(F(1,4),True),(F(1,3),True)]:
        r=endpoint(mark,t,limited)
        results.append(r)
        print(mark+1,t,"limited" if limited else "free",*r[:5])
print("Ternary endpoints, accepted, empty, depth, requiring gap, special branch, least endpoint margin")
print(len(results),sum(r[0] for r in results),sum(r[1] for r in results),max(r[2] for r in results),
      sum(r[3] for r in results),sum(r[4] for r in results),min(r[5] for r in results))
print("The normalized excess in the positive-triple case is greater than 1/2100.")
