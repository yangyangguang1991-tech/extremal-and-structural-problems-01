"""Rational checks for the finite constants and Poisson transforms."""
from fractions import Fraction as F
from math import comb, factorial


def transform(m, t):
    f=lambda x:(x-m)*(x-t)*(x-t-1)
    assert all(f(x)<=0 for x in range(m+1))
    v=list(map(f,range(4)))
    out=[]
    for i in range(4):
        out.append(F(v[0],factorial(i)))
        v=[y-x for x,y in zip(v,v[1:])]
    return out


def test(m,left,right):
    if m in (4,6):
        a=(m-2)//2
        f=lambda x:2*(x**a*(x-a-2))**2-factorial(m)
        assert F(left)>a+2
    else:
        c=transform(m,m-5)
        assert c==([-42,30,-9,1] if m==7 else [-96,54,-12,1])
        f=lambda x:sum(k*x**i for i,k in enumerate(c))
    assert f(F(left))<0<f(F(right))
    print(m,left,right)


for inp in [(4,"3.89041871","3.89041872"),(6,"4.81752816","4.81752817"),
            (7,"4.28790975","4.28790976"),(8,"5.10714756","5.10714757")]:
    test(*inp)

tests=0
for q in range(2,10):
    t=F(1,q)
    w=t*(1-t)
    for n in range(2,17):
        for k in range(n+1):
            e=[sum(comb(k,l)*comb(n-k,j-l)*(1-t)**l*(-t)**(j-l)
                   for l in range(j+1)) for j in range(n+1)]
            for j in range(n):
                d=n*t+j*(1-2*t)
                assert k*e[j]==(j+1)*e[j+1]+d*e[j]+(n-j+1)*w*(e[j-1] if j else 0)
                tests+=1
print("Recurrence checks",tests)
