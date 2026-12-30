"""Independent finite checks of the symmetric-state and ladder examples."""
from itertools import combinations
from collections import Counter
from math import comb

def check(b):
    if not b:
        raise ArithmeticError('independent calculation failed')

def moment():
    for n,b,c,expected in [(9,1,5,-20),(10,1,2,-30),(11,1,1,-16),(12,3,1,-448)]:
        masses = {0:comb(n-4,4)**2*c,4:b,8:c}
        Z = sum(comb(n,k)*v for k,v in masses.items())
        def string(i,r):
            # Count completions for a particular retained bit string.
            return sum(value*comb(n-r,k-i) for k,value in masses.items() if k>=i)
        a,d,e,f,g = [string(i,4) for i in range(5)]
        h,j,k = [string(i,5) for i in (1,2,3)]
        check(h*k-j*j==expected and a+4*d+6*e+4*f+g==Z)
        minors = (a*e-d*d,a*(e*g-f*f)+d*(f*e-d*g)+e*(d*f-e*e),d*f-e*e)
        if n>9:
            check(min(minors)>0)
        else:
            check((a-10,d,e,f,g-10)==(120,10,10,10,16))
        print('A172',n,Z,(a,d,e,f,g),(h,j,k),expected,minors)


if __name__=="__main__":
    moment()
