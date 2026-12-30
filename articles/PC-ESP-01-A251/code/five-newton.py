"""Exact independent linearization of the five-qubit seed by bit strings."""
from fractions import Fraction as Q

seeds=[
  [92902336777624,-37002105632746],
  [99839142396082,5669713009915],
  [58960249274933,80769356846751],
  [98495680975917,-17280070286038],
  [99294492403914,11857646404286],
  [94408128779938,-32971278717555],
  [99814314325694,6091194931335]
]

def check(ok):
    if not ok:
        raise ArithmeticError("five-qubit check failed")

I=(0,1)
def mul(z,w):
    x,y=z
    u,v=w
    return (x*u-y*v,x*v+y*u)

def bar(z):
    return z[0],-z[1]

root=[(Q(a*a-b*b,a*a+b*b),Q(2*a*b,a*a+b*b)) for a,b in seeds]

def pair(x):
    # Class: empty, singleton, adjacent or nonadjacent pair.
    n=bin(x).count("1")
    if n<2:
        return n
    return 2 if x & ((x<<1 | x>>4)&31) else 3

def table(t):
    # Multiply every amplitude by exp(i theta/2) to eliminate square roots.
    # Each term is a value and a vector of seven integral exponents.
    c={}
    for x in range(32):
        if bin(x).count("1")>2:
            continue
        k=pair(x)
        e=-1 if k==2 else 1
        c[x]=[]
        c[x^31]=[]
        for s in (1,-1):
            a=[int(k>0),int(k==2),int(k==3),0,0,0,0]
            a[3+k]=s
            z=(Q(1,2),0)
            for r,j in zip(root,a):
                if j:
                    z=mul(z,r if j==1 else bar(r))
            if s==1:
                z=mul(z,t)
            c[x].append((z,a))
            c[x^31].append(((e*s*z[0],e*s*z[1]),a))
    return c

def correlations(t,bit):
    c=table(t)
    X,Y,Z=([Q(0)]*8 for _ in range(3))
    for x in c:
        for y in ([x] if bit&x else [x,x|bit]):
            for z,a in c[x]:
                for w,b in c[y]:
                    u,v=mul(bar(z),w)
                    for j in range(8):
                        r,h=(u,v) if not j else (-(b[j-1]-a[j-1])*v,(b[j-1]-a[j-1])*u)
                        if y==x:
                            Z[j]+=(-1 if x&bit else 1)*r
                        else:
                            X[j]+=2*r
                            Y[j]+=2*h
    return X,Y,Z

F=[]
for t in ((1,0),I,(-1,0)):
    X,Y,Z=correlations(t,1)
    for k in range(1,5):
        check((X,Y,Z)==correlations(t,1<<k))
    if t==(1,0):
        goal=Z[:]
    if t==I:
        U=[-2*h for h in Z]
    for W in (X,Y):
        F.append([x-t[0]*y for x,y in zip(W,goal)])
F.insert(0,U)
# Solve the augmented system [H | F | identity] exactly.
A=[a[1:]+a[:1]+[Q(int(i==j)) for j in range(7)] for i,a in enumerate(F)]
for j in range(7):
    k=next(k for k in range(j,7) if A[k][j])
    A[j],A[k]=A[k],A[j]
    A[j]=[x/A[j][j] for x in A[j]]
    for i in range(7):
        if i!=j:
            A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[j])]
check(max(sum(map(abs,a[8:])) for a in A)<100)
check(max(abs(a[7]) for a in A)<Q(9,10**15))
check(Q("4.630835575320627")<goal[0]<Q("4.630835575320628"))
print("Five sites, three samples, exact 7 by 7 inverse. Correction below 9e-15.")
print("Lower bound with a ball of radius 1e-14: 4.6308355753205")
