"""Compare balanced split bounds with exact finite-dimensional minimization."""
from fractions import Fraction

def best(n,m):
    weights=[Fraction(d+1,n+1)**d for d in range(n+1)]
    z=weights
    for _ in range(1,m):
        z=[min(z[j-k]*weights[k] for k in range(j+1)) for j in range(n+1)]
    return z[n]

def main():
    checks=0
    for n in range(1,21):
        for m in range(2,n+4):
            a,b=divmod(n,m)
            balanced=(Fraction(a+1,n+1)**(a*(m-b))*
                      Fraction(a+2,n+1)**((a+1)*b))
            if balanced!=best(n,m):
                raise ArithmeticError((n,m))
            if not (balanced>Fraction(n+1,n*m+1)**n and
                    (balanced==Fraction(2,n+1)**n)==(m>=n)):
                raise ArithmeticError((n,m,"comparison"))
            checks+=1
    print("balanced minima",checks)
    for n,m in [(3,2),(4,2),(5,2),(5,3),(6,3)]:
        print("n",n,"m",m,"section bound",Fraction(n+1,n*m+1)**n,"split bound",best(n,m))

if __name__=="__main__":
    main()
