"""Odd derivatives of cosine powers. Integer bounds on complementary intervals.
Python 3.11 or later. No external data or dependencies.
"""
from math import comb, factorial
import sys
if not __debug__:
    raise RuntimeError("Enable assertions.")
LEVEL = 16
GRID = 1 << LEVEL

def halves(vector):
    # Common positive factor 2**m, where m is the degree.
    l, r = [], []
    for k in range(len(vector)-1, -1, -1):
        l.append(vector[0] << k)
        r.append(vector[-1] << k)
        vector = [x+y for x,y in zip(vector,vector[1:])]
    return l, r[::-1]

def left_limit(vector,old):
    # The union of all accepted left pieces is [0,x/GRID].
    x = 0
    if min(vector)>0:
        return old
    for j in range(LEVEL-1,-1,-1):
        l,r = halves(vector)
        if min(l)>0:
            x += 1<<j
            if x>=old:
                return old
            vector = r
        else:
            vector = l
    assert 0 < x <= old
    return x

def value(a,u,d):
    z=a[-1]
    t=1
    for x in a[-2::-1]:
        t *= d
        z=z*u+x*t
    return z

def sample(a):
    n=len(a)
    d=1<<32
    # The signs only select a witness. The proof needs no isolated roots.
    v=[0]*(n+1)
    for k,b in enumerate(a):
        v[k]+=(2*k+1)*b
        v[k+1]-=2*(k+1)*b
    l=0
    for j in range(1,8*n+1):
        h=(d*j*j)//(8*n)**2
        if value(v,h,d)<=0:
            break
        l=h
    assert 0<=l<h<=d
    while l+1<h:
        x=(l+h)//2
        if value(v,x,d)>0:
            l=x
        else:
            h=x
    best=max(x*(d-x)*value(a,x,d)**2 for x in (l,h))
    assert best>0
    return best,d**(2*n)

def exclude(c,cut):
    # c is proportional to degree-2n Bernstein controls of H(w)-H.
    leaves=depth=0
    stack=[(c,0,0)]
    while stack:
        a,j,i=stack.pop()
        if (i+1)*GRID <= (cut<<j):
            continue
        if min(a)>0:
            leaves+=1
            depth=max(depth,j)
            continue
        assert j<40,("Depth limit",cut,i)
        left,right=halves(a)
        stack.extend(((left,j+1,2*i),(right,j+1,2*i+1)))
    return leaves,depth

def degree(n):
    m=n-1
    weights=[comb(2*n,n-j) for j in range(1,n+1)]
    powers=[[(-4)**k*comb(j+k,2*k+1) for j in range(k+1,n+1)] for k in range(n)]
    transforms=[[comb(m-j,i-j) for j in range(i+1)] for i in range(n)]
    scale=[factorial(k)*factorial(m-k) for k in range(n)]
    norm=[factorial(k)*factorial(2*n-k) for k in range(2*n+1)]
    cut=GRID
    r=1
    leaves=depth=0
    while 5*n*(n-1)**r > n**r:
        y=[w*j**r for j,w in enumerate(weights,1)]
        a=[sum(x*z for x,z in zip(px,y[k:])) for k,px in enumerate(powers)]
        # b is the unnormalized Bernstein expansion P = sum b_i u^i (1-u)^(m-i).
        b=[sum(x*z for x,z in zip(row,a)) for row in transforms]
        assert a[0]>0 and b[0]==a[0]
        cut=left_limit([x*z for x,z in zip(b,scale)],cut)
        if cut<GRID:
            v,d=sample(a)
            prod=[0]*(2*n+1)
            for i,x in enumerate(b):
                for j,z in enumerate(b):
                    prod[i+j+1]+=x*z
            upper=v*factorial(2*n)
            c=[upper-d*x*z for x,z in zip(prod,norm)]
            k,t=exclude(c,cut)
            leaves+=k
            depth=max(t,depth)
        r+=2
    return (r-1)//2,r,leaves,depth

if __name__=="__main__":
    end=int(sys.argv[1]) if len(sys.argv)>1 else 40
    assert end>=2
    print("Degree,Finite orders,First analytic order,Excluded intervals,Depth")
    for n in range(2,end+1):
        print(n,*degree(n),sep=",",flush=True)
