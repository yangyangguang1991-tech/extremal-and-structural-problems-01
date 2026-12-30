"""Exact inertia from Descartes' rule for a real-rooted characteristic polynomial."""
from flint import fmpz_mat as Mat
from math import prod
import numpy as np
def inertia(B):
    P=Mat(B.tolist()).charpoly()
    signs=[v>0 for v in P if v!=0]
    return sum(a!=b for a,b in zip(signs,signs[1:]))
def witness(K,h,l,e):
    x=np.arange(K.shape[1],dtype=object)
    a=(1+(x*x+7*e)%13)*(x<h)
    b=(1+(3*x+5*e)%17)*(x>=h)
    u,v=K@a,K@b
    return sum((v[t]*a-u[t]*b)*v[2*l-1-t] for t in (l-1,l))
def matrix(m,n,e,p):
    return (1+e+np.outer(np.arange(1,m+1,dtype=object),np.arange(1,n+1,dtype=object)))**p
def prefixes(C):
    m,n=C.shape
    Q=np.array([[C[:i+1,:j+1].sum() for j in range(n)] for i in range(m)])
    assert (Q>0).all()
    return Q
def square():
    cases=total=odd=0
    for n in range(2,10):
        for p in range(1,6):
            for h in range(1,n):
                for e in range(8):
                    K=matrix(n,n,e,p)
                    x=witness(K,h,h,e)
                    C=K*np.outer(x,x)
                    v=C.sum(axis=1)
                    assert (v>0).all()
                    Q=prefixes(C)
                    odd+=sum(int(Q[i,j]<Q[i,i]) for i in range(h,n) for j in range(i+1,n))
                    assert inertia(C-np.diag(v))==1
                    assert inertia(C*matrix(n,n,1,1)[::-1,::-1]-np.diag(v))>=2
                    cases+=1
                    total+=Q.size
    from fractions import Fraction
    from math import factorial
    for d in range(1,61):
        # Direct spherical moments divided by the exponential factorial.
        g=Fraction(1)
        for j in range(1,101):
            u=Fraction(prod(range(1,2*j,2)),prod(range(d,d+2*j,2))*factorial(2*j))
            assert (2*j)*(2*j+d-2)*u==g
            g=u
    assert (cases,total,odd)==(1440,69600,7436)
    print(cases,total,odd)
def rectangle():
    a=b=c=0
    for m in range(2,7):
        for n in range(2,8):
            for p in range(1,4):
                for i in range(1,m):
                    for j in range(1,n):
                        e=m+n+p+i+j
                        K=matrix(m,n,e,p)
                        C=K*np.outer(witness(K.T,i,j,e),witness(K,j,i,e+2))
                        A,B=C.sum(axis=1),C.sum(axis=0)
                        assert (A>0).all() and (B>0).all()
                        def count(X,t):
                            # Schur complement in the symmetric dilation.
                            return inertia(np.block([[-t*np.diag(A),X],[X.T,-t*np.diag(B)]]))
                        assert count(C,1)==1
                        Y=C*matrix(m,n,0,1)[::-1,::-1]
                        assert count(Y,1)>=2 and count(Y,2)>=2
                        a+=1
                        b+=m!=n
                        c+=prefixes(C).size
    assert (a,b,c)==(945,780,23520)
    print(a,b,c)
rectangle()
