"""Recompute uniform cutoffs by signed subset determinants and integer differences."""
from math import comb, prod

def determinant(A):
    result={0:1}
    for row in A:
        step={}
        for subset,partial in result.items():
            for j,value in enumerate(row):
                if subset>>j&1:
                    continue
                destination=subset|(1<<j)
                sign=(-1)**((subset>>(j+1)).bit_count())
                step[destination]=step.get(destination,0)+sign*partial*value
        result=step
    return result[(1<<len(A))-1]

def tests(k,N):
    r=k//2
    b=r+1
    W=[N*i//b for i in range(1,r+1)]+[0]*(k%2)
    def fall(x,a):
        return prod(range(x-a+1,x+1))
    M=[sum(fall(x,j)*fall(N-j,k-j) for x in W) for j in range(k+1)]
    T=M[:]
    for i in range(1,b):
        for _ in range(2):
            T=[b*y-i*x for x,y in zip(T,T[1:])]
    yield -T[k%2]
    def gram(v,n):
        for size in range(1,n+1):
            yield determinant([v[i:i+size] for i in range(size)])
    if k%2:
        yield from gram(M,r+1)
        yield from gram([x-y for x,y in zip(M[1:],M[2:])],r)
    else:
        yield from gram(M[1:],r)
        yield from gram([x-y for x,y in zip(M,M[1:])],r)

def confirm(k,start):
    b=k//2+1
    degree=k*((k+1)//2)
    for n in range(start,start+b):
        if n//b<k+1:raise ArithmeticError("weight separation")
        samples=[list(tests(k,n+b*j)) for j in range(degree+1)]
        for y in zip(*samples):
            if y[0]<=0:raise ArithmeticError((k,n,"sign"))
            for order in range(1,degree+1):
                c=sum((-1)**(order-j)*comb(order,j)*y[j] for j in range(order+1))
                if c<0:raise ArithmeticError((k,n,order))
    print(k,start,b,degree,"positive")

for k,n in enumerate([6,8,15,18,38,50,112,149,296,401,790],2):
    confirm(k,n)
# Extra rational test of the all-N sufficient constant.
from fractions import Fraction as F
assert all(n<=6*r*r for r,n in enumerate([8,15,18,38,50,112,149,296,401],2))
a=F(13,625)
delta=F(1,120)
assert 4*a*(1+F(1,4**11))<F(9,100)-F(1,160)
assert F(1,132)+delta<a
assert F(126,736)<F(13,73)
assert F(144,1000)**2<a and F(1116,10000)**2<a-delta and F(989,1000)**2<1-a
bound=2*F(13,73)/((F(144,1000)+F(1116,10000))*F(989,1000))
assert bound**2<2
assert 726*a*(1-a)>14
tail=F(9,4)*(F(3,14)+F(1,196))
assert tail<F(1,2) and F(577,1000)**2<F(1,3)
assert 4/(1+F(577,1000))**2<F(81,50)
assert (4+F(81,50))/2<3
print("Angle error squared at most",bound**2)
print("Relative second moment of tail at most",tail)
