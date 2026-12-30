"""Direct enumeration of negative principal minors over Q(sqrt(5))."""
from itertools import combinations, permutations
from math import comb
def add(x,y):return x[0]+y[0],x[1]+y[1]
def scale(x,a):return a*x[0],a*x[1]
def mul(x,y):return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def neg(x):
    a,b=x
    return (a<0 if b==0 else (a<0 and a*a>5*b*b if b>0 else a<=0 or a*a<5*b*b))
def require(x):
    if not x:raise ArithmeticError("Certificate error")
def minor(A,I):
    z=(0,0)
    for p in permutations(I):
        t=(1,0)
        for i,j in zip(I,p):t=mul(t,A[i][j])
        z=add(z,scale(t,(-1)**sum(x>y for x,y in combinations(p,2))))
    return z
def run(N,r,H,q):
    def gram(k,i,j):
        t=(0,0)
        for a in range(N-k+1):
            t=add(t,scale(mul(H.get(a+i,(0,0)),H.get(a+j,(0,0))),comb(N-k,a)))
        return t
    for i in range(r+1):
        for j in range(r+1):
            require(gram(r,i,j)==(q[i]*(i==j),0))
    # One string of each weight suffices for the minor.
    V=[(a,b) for a in range(2) for b in range(r+1)]
    A=[[gram(r+1,b+u,a+v) for b,v in V] for a,u in V]
    for k in range(1,6):
        for I in combinations(range(len(V)),k):
            det=minor(A,I)
            if neg(det):
                print("N",N,"retained",r+1,"site and weight",[V[i] for i in I],"determinant (constant, radical)",det)
                return
    raise ArithmeticError("No short certificate")
if __name__=="__main__":
    run(6,3,{1:(1,0),5:(1,0)},[3,1,1,3])
    run(9,4,{0:(0,-5),4:(1,0),8:(0,1)},[130,10,10,10,26])
    run(12,5,{0:(-35,0),4:(1,0),8:(1,0),12:(-35,0)},[1260,36,28,28,36,1260])
