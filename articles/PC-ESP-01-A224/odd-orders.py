"""Check lower odd derivative signs in the limiting polynomial by integer arithmetic.
Standard Python 3.10 or later. No data files. The integer comparisons are exact.
"""
from math import comb, factorial
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")

def evaluate(a, x, d):
    # Homogeneous evaluation of a polynomial in ascending monomial order.
    v, h = a[-1], d
    for c in reversed(a[:-1]):
        v = v*x + c*h
        h *= d
    return v

def advance(a):
    # Twice the polynomial for the second negative derivative.
    return [2*(j+1)**2*v-(j+1)*(2*j+3)*(a[j+1] if j+1<len(a) else 0)
            for j, v in enumerate(a)]

def peak_sample(a):
    # The sample only supplies a lower bound. The proof never uses its optimality.
    n = len(a)
    q = [0]*(n+1)
    for j,v in enumerate(a):
        q[j] -= (2*j+1)*v
        q[j+1] += (2*j+2)*v
    d = (8*n)**2
    hi = d
    for k in range(1,8*n+1):
        lo = d-k*k
        if evaluate(q,lo,d) <= 0:
            break
        hi = lo
    assert 0<=lo<hi<=d
    for step in range(35):
        lo,hi,d = 2*lo,2*hi,2*d
        c = (lo+hi)//2
        if evaluate(q,c,d)>0:
            hi = c
        else:
            lo = c
    v = lo
    best = v*(d-v)*evaluate(a,v,d)**2
    assert best>0
    return best, d**(2*n)

def power_on_segment(a, start, step, d):
    # Monomial coefficients of d^m P((start+step*t)/d).
    b = [a[-1]]
    scale = 1
    for v in reversed(a[:-1]):
        scale *= d
        b = [start*b[0]+scale*v]+[start*y+step*x for x,y in zip(b,b[1:])]+[step*b[-1]]
    return b

def controls(a):
    m = len(a)-1
    c = [v*factorial(j)*factorial(m-j) for j,v in enumerate(a)]
    return [sum(comb(i,j)*c[j] for j in range(i+1)) for i in range(m+1)]

def safe_tail(a, previous, d):
    # Positive coefficients in every lower odd order on [hi/d,1].
    lo,hi=previous-1,d
    while hi-lo>1:
        v=(lo+hi)//2
        b=power_on_segment(a,v,d-v,d)
        if min(controls(b))>0:
            hi=v
        else:
            lo=v
    assert previous<=hi<d and min(controls(power_on_segment(a,hi,d-hi,d)))>0
    return hi

def halves(b):
    # Midpoint de Casteljau. Each child is scaled by 2^m.
    m=len(b)-1
    left,right=[],[]
    for k in range(m,-1,-1):
        left.append(b[0]<<k)
        right.append(b[-1]<<k)
        b=[x+y for x,y in zip(b,b[1:])]
    return left,right[::-1]

def exclude(a, end, d):
    if end==0:
        return 0,0
    n=len(a)
    val,den=peak_sample(a)
    g=[0]*(2*n+1)
    for i,u in enumerate(a):
        for j,v in enumerate(a):
            g[i+j+1]+=u*v
            g[i+j+2]-=u*v
    c=controls(power_on_segment(g,0,end,d))
    goal=val*factorial(2*n)*d**(2*n)
    stack=[(c,0)]
    leaves=depth=0
    while stack:
        b,j=stack.pop()
        if max(b)*den < (goal<<(2*n*j)):
            leaves+=1
            depth=max(depth,j)
        else:
            if j>=60:
                raise ArithmeticError((n,end,d,"unresolved cell"))
            stack.extend((t,j+1)for t in halves(b))
    return leaves,depth

def degree(n):
    a=[0]*(n-1)+[1]
    d=2**16
    safe=depth=total=0
    r=1
    while 4*n**3*(n-1)**r > n**r:
        safe=safe_tail(a,safe,d)
        try:
            leaves,j=exclude(a,safe,d)
        except ArithmeticError:
            print("Unsettled at degree and order",n,r)
            raise
        total+=leaves
        depth=max(depth,j)
        a=advance(a)
        r+=2
    print(n,(r-1)//2,r,total,depth,sep=",",flush=True)
    return (r-1)//2,total,depth

if __name__=="__main__":
    limit=int(sys.argv[1]) if len(sys.argv)>1 else 24
    assert limit>=2
    print("Degree,Odd orders tested,First order covered by tail,Intervals excluded,Maximum depth")
    for n in range(2,limit+1):
        degree(n)
