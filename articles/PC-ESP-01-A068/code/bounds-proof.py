"""Rational checks for the concavity bound. Does not test physical inputs."""
from fractions import Fraction as Q
import json

def check(condition):
    if not condition:
        raise ArithmeticError("rational comparison failed")

def main():
    lo, hi = Q(173,100), Q(174,100)
    check(lo**2 < 3 < hi**2)
    a,b = 1+lo/2,1+hi/2
    u,v = (3-hi)/6,(3-lo)/6
    q=Q(1,8)
    # The intervals enclose c and 1/(2c+1), respectively.
    check(1-(2+2*b)*q > 0)
    check(a > (1+b)*q)
    check(1/(1+a) < (1-q)/2)
    A = (a-1)/6 + u*u
    D = (2*b*b+4*b+Q(5,2))/12-(u+u*u)/4
    check(A > Q(18,100))
    check(0 < D < Q(142,100))
    check(A > D*q)
    # Formal arithmetic in Q[s]/(s^2-3).
    def mul(x,y):
        return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    r=(Q(1,2),-Q(1,6))
    check(mul(r,(3,1))==(1,0))
    check(mul(r,(1-r[0],-r[1]))==(Q(1,6),0))
    print(json.dumps({"q_max":str(q),"A_lower":str(A),"D_upper":str(D),
                      "positive_margin":str(A-D*q)},sort_keys=True))

if __name__=="__main__":
    main()
