"""Auxiliary audits independent of the article programs. Python 3.10+."""
from fractions import Fraction as F
from math import factorial, comb, isqrt
from itertools import product, combinations
from collections import Counter

def require(cond):
    if not cond:
        raise ArithmeticError("comparison failed")

def phases():
    s, t=F(15198,1000), F(14143,10000)
    require(s*s<231 and t*t>2)
    gap=36*s/25*(1-2*F(22,7)**2/(3*640))-16-4*t
    require(gap>0)
    print("A221 positive rational margin",gap)


if __name__=="__main__":
    phases()
