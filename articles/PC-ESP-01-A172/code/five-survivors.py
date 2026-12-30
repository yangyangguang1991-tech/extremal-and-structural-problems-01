"""Scaled diagonals for four and five survivors, checked with integers."""
from math import comb
def B(n,k):
    return comb(n,k) if 0<=k<=n else 0
for n,b,c in [(9,1,5),(10,1,2),(11,1,1),(12,3,1)]:
    a=c*comb(n-4,4)**2
    z=a+comb(n,4)*b+comb(n,8)*c
    def q(r,j):return (a if j==0 else 0)+B(n-r,4-j)*b+B(n-r,8-j)*c
    U,V,W,X,Y=v=[q(4,j) for j in range(5)]
    p,t,u=[q(5,j) for j in range(1,4)]
    det=U*W*Y+2*V*W*X-Y*V**2-U*X**2-W**3
    minors=(U*W-V**2,det,V*X-W**2)
    if n==9:
        if v!=[130,10,10,10,26]:raise ArithmeticError
    elif min(minors)<=0:raise ArithmeticError
    if p*u>=t*t or sum(comb(4,i)*q(4,i) for i in range(5))!=z:raise ArithmeticError
    print(n,z,v,(p,t,u),p*u-t*t,minors)
