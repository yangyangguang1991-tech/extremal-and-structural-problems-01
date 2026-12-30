"""Exact pair moments of sections. Check a representative of each Leech moment type."""
from itertools import product,combinations
from math import prod,comb
from fractions import Fraction as Q
from collections import Counter
import numpy as np
def moment(d,k):
    return Q(0) if k%2 else Q(prod(range(1,k,2)),prod(range(d,d+k,2)))
def kernel(d,n,t,f):
    c=np.convolve(f,f)
    if t%2:c=np.convolve(c,[1,1])
    assert len(c)==t+1
    assert n*sum(int(x)*moment(d,k) for k,x in enumerate(c))==sum(f)**2*(1+t%2)>0
def certify(A,m,d,n,t,f):
    kernel(d,n,t,f)
    assert len(A)==n and all((A*A).sum(axis=1)==m)
    dots=Counter()
    for i in range(0,n,160):
        v,c=np.unique(A[i:i+160]@A.T,return_counts=True)
        dots.update(dict(zip(map(int,v),map(int,c))))
    assert dots[m]==n
    for k in range(t+1):
        assert sum(u**k*z for u,z in dots.items())==moment(d,k)*n*n*m**k
    print(d,n,t,sorted(dots))
def pairs(d,v):
    A=np.zeros((4*comb(d,2),d),dtype=np.int32)
    for h,((i,j),(a,b)) in enumerate(product(combinations(range(d),2),product((-v,v),repeat=2))):
        A[h,i]=a
        A[h,j]=b
    return A
def section(A,x,t,h):
    assert x@x==t*h
    return h*A[A@x==t]-x
kernel(3,12,5,[-1,0,5])
# In Z[phi] use the identity phi^2=phi+1.
Z=[]
for x,y in product((-1,1),repeat=2):
    for i in range(3):Z.append(np.roll(np.array([[0,0],[x,0],[0,y]]),i,axis=0))
for v in Z:
    C=Counter()
    for w in Z:
        a,b,c,d=v[:,0],v[:,1],w[:,0],w[:,1]
        C[int(a@c+b@d),int(a@d+b@c+b@d)]+=1
    assert C=={(2,1):1,(-2,-1):1,(0,1):5,(0,-1):5}
for i in range(3):assert 2+Q(10,5**i)==12*moment(3,2*i)
A=np.vstack((pairs(8,2),[x for x in product((-1,1),repeat=8) if prod(x)==1]))
certify(A,8,8,240,7,[0,-1,0,4])
B=section(A,A[0],4,2)
certify(B,24,7,56,5,[-1,0,9])
certify(section(B,B[0],8,3),192,6,27,4,[-1,2,8])
G=np.zeros((12,24),dtype=np.int32)
for i in range(12):G[i,np.array([0,1,5,6,7,9,11])+i]=1
G[:,23]=1
assert not (G@G.T%2).any()
C=np.array(list(product(range(2),repeat=12)),dtype=np.int32)@G%2
assert len(np.unique(C,axis=0))==4096 and set(C.sum(axis=1))=={0,8,12,16,24}
O=C[C.sum(axis=1)==8]
assert len({s for o in O for s in combinations(o.nonzero()[0],5)})==comb(24,5)==len(O)*56
Y=np.zeros((len(O),128,24),dtype=np.int32)
T=np.array([u for u in product((-2,2),repeat=8) if prod(u)>0])
for o,y in zip(O,Y):y[:,o==1]=T
L=np.vstack([pairs(24,4),Y.reshape(-1,24),((1-2*C[:,None,:])*(1-4*np.eye(24,dtype=np.int32))).reshape(-1,24)])
assert len(L)==196560 and ((L*L).sum(axis=1)==32).all()
kernel(24,len(L),11,[0,1,0,-20,0,64])
# By dual distance eight, an odd support of size <=11 must be an octad
# to escape sign cancellation. Test all possible even additions to that support.
def partitions(n,m=5):
    if n==0:yield ()
    for j in range(1,min(n,m)+1):
        for t in partitions(n-j,j):yield (j,)+t
checks=0
for k in range(6):
    for pat in partitions(k):
        d=len(pat)
        vals=np.ones(len(L),dtype=np.int64)
        for i,j in enumerate(pat):vals*=L[:,i].astype(np.int64)**(2*j)
        assert int(vals.sum())*prod(range(24,24+2*k,2))==len(L)*32**k*prod(prod(range(1,2*j,2)) for j in pat)
        checks+=1
o=O[0]
v=np.prod(L[:,o==1],axis=1,dtype=np.int64)
assert v.sum()==0 and not (v@(L*L)).any()
print(len(L),checks)
x=np.array([4,4]+[0]*22)
y=np.array([5]+[1]*23)
certify(section(L,x,16,2),96,23,4600,7,[0,-1,0,9])
J=section(L,y,24,2)
certify(J,80,23,552,5,[-1,0,25])
certify(section(J,J[0],16,5),1920,22,275,4,[-1,2,24])
