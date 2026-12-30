"""Coefficient check in Z[X,Y], clearing X^3 Y^3 (Y-X)^2 first."""
from math import comb
def poly(*terms):
    # terms are factor, X power, Y power, power of Y-X, allowing denominators
    out={}
    for k,a,b,c in terms:
        a+=3
        b+=3
        c+=2
        assert min(a,b,c)>=0
        for j in range(c+1):
            key=(a+j,b+c-j)
            out[key]=out.get(key,0)+k*(-1)**j*comb(c,j)
    return {k:v for k,v in sorted(out.items()) if v}
def neg(terms):
    return [(-k,a,b,c) for k,a,b,c in terms]
# Derivative of C_ij and derivative with j and k exchanged.
D=[(2,-2,0,-2),(-2,-3,0,-1),(2,-3,-1,0)]
E=[(2,0,-2,-2),(2,0,-3,-1),(2,-1,-3,0)]
H=[(2,-1,-1,-2)]
A=[(1,-2,0,-2)]
B=[(1,0,-2,-2)]
C=[(1,-2,-2,0)]
assert poly(*D)==poly(*E)==poly(*H)==poly(*(A+B+neg(C)))
for left,right in zip([neg(D)+C,D+neg(A),A+neg(C)],
                      [neg(E)+C,B+neg(C),E+neg(B)]):
    assert poly(*left)==poly(*right)
# D_k L_j and D_j L_k, with X=a_j-p, Y=a_k-p.
P=[(2,-1,0,-2),(-1,-2,0,-1),(1,-2,-1,0)]
Q=[(2,0,-1,-2),(1,0,-2,-1),(1,-1,-2,0)]
assert poly(*P)==poly(*Q)==poly((1,-1,0,-2),(1,0,-1,-2))
print('Common weighted coefficient derivative',poly(*D))
print('Three homogeneous row coefficients agree')
print('Common weighted transport derivative',poly(*P))
