"""Auxiliary audits independent of the article programs. Python 3.10+."""
from fractions import Fraction as F
from math import factorial, comb, isqrt
from itertools import product, combinations
from collections import Counter

def require(cond):
    if not cond:
        raise ArithmeticError("comparison failed")

def short():
    for m, floor8 in ((4,383828504),(6,470818759)):
        M=m//2+1
        for j in range(2):
            a=F(floor8+j,10**8)
            z=2*a**M/factorial(M)
            k=isqrt(z.numerator*10**40//z.denominator)
            # Enclose the square root then compare the unsquared formula.
            lo, hi=F(k,10**20), F(k+1,10**20)
            require(lo**2<=z<hi**2 and lo//1==hi//1)
            t=lo//1
            low,high=[a*t*(2*x-t-1)-M*z for x in (lo,hi)]
            require(high<0 if j==0 else low>0)
            print("A204",m,a,t,"below" if j==0 else "above")


if __name__=="__main__":
    short()
