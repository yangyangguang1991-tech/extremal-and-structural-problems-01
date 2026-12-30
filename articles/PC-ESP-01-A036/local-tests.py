"""Exact finite tests of both majorization criteria on integer-embedded spectra."""
from itertools import product
from collections import Counter
from itertools import accumulate

def check(flag):
    if not flag:raise ArithmeticError("majorization check failed")

def spectrum(x):
    D=len(x)
    p=[]
    for shift in range(D):
        s=[x[i]*x[i^shift] for i in range(D)]
        step=1
        while step<D:
            for i in range(D):
                if (i&step)==0:s[i],s[i+step]=s[i]+s[i+step],s[i]-s[i+step]
            step*=2
        p.extend(t*t for t in s)
    return sorted(p,reverse=True)

def frame(n,tilt):
    if not tilt:return [[int(i==j) for j in range(n)] for i in range(n)]
    v=[i+1 for i in range(n)]
    d=sum(a*a for a in v)
    A=[[d*int(i==j)-2*v[i]*v[j] for j in range(n)] for i in range(n)]
    check(all(sum(v*w for v,w in zip(a,b))==d*d*int(i==j)
              for i,a in enumerate(A) for j,b in enumerate(A)))
    return A
counts=Counter()
for L in [1,2]:
    m=2*L
    n=4*L
    D=m*n
    for a,b in [(1,0),(1,1),(4,1),(2,1),(3,2),(5,2)]:
        t=(a*a-b*b)**2
        u=4*a*a*b*b
        z=t+u
        benchmark=sorted([z,t,u]*(D//2)+[0]*(D*D-3*D//2),reverse=True)
        for j,k in product((0,1),repeat=2):
            A=frame(m,j)
            B=frame(n,k)
            f=[sum((a if t<L else b)*p[t]*q[t] for t in range(m)) for p in A for q in B]
            w=sum(v*v for v in f)**2
            scores=spectrum(f)
            check(sum(scores)==D*w)
            check(all(x*z<=y*w for x,y in zip(accumulate(scores),accumulate(benchmark))))
            for r in (t,u):
                check(sum(max(i*z-r*w,0) for i in scores)<=w*sum(max(v-r,0) for v in benchmark))
            if j==k==0:
                check(all(x*z==y*w for x,y in zip(scores,benchmark)))
                check(scores.count(w)==(D if min(t,u)==0 else D//2))
            counts[D]+=1
print("Embedded states by total dimension",sorted(counts.items()))
print("Prefix comparisons",sum(k*k*v for k,v in counts.items()),"threshold comparisons",2*sum(counts.values()))
