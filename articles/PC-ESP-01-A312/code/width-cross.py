"""Rational cross-check of the curvature sign tests by tensor interpolation."""
from fractions import Fraction as F
from math import comb, lcm
from itertools import product

deg = (8,5,2)
idx = list(product(*(range(n+1) for n in deg)))

def targets(case,r,t,q):
    w = 1-r*r*t
    A = 2*w*((1+q)*(1-2*r*r*t)-r*(1-q))
    B = 7*w*(r*(1-t)-q*(1-r)*(1-r*t))
    # Odd part of (1-r v)^4 (1+v)^3 divided by v.
    C = q*sum(comb(4,i)*(-r)**i*comb(3,j)*t**((i+j-1)//2)
              for i in range(5) for j in range(4) if (i+j)%2)
    V = r*(1-t)
    conditions = [(C,4*C+B),(4*A*C-B*B,),(2*A*V+B,A*V*V+B*V+C)]
    return (25*r*r*t-4,*conditions[case])

def inverse(n):
    mat = [[F(comb(n,j)*i**j*(n-i)**(n-j),n**n) for j in range(n+1)] +
           [F(i==j) for j in range(n+1)] for i in range(n+1)]
    for i in range(n+1):
        d = mat[i][i]
        mat[i] = [x/d for x in mat[i]]
        for k in range(n+1):
            if k != i:
                m = mat[k][i]
                mat[k] = [x-m*y for x,y in zip(mat[k],mat[i])]
    return [row[n+1:] for row in mat]

def apply(tab,axis,mat):
    return {k:sum(c*tab[k[:axis]+(i,)+k[axis+1:]]
                  for i,c in enumerate(mat[k[axis]]) if c) for k in idx}

def split(n,side):
    # Scaled de Casteljau subdivision on [0,1/2] and [1/2,1].
    return [[(comb(i,j)*2**(n-i) if side==0 else comb(n-i,n-j)*2**i)
             for j in range(n+1)] for i in range(n+1)]

def prove(tabs,level=0):
    if min(tabs[0].values())>0:
        return 1,1,level
    if all(min(t.values())>0 for t in tabs[1:]):
        return 1,0,level
    if level>=39:
        raise ArithmeticError('inconclusive')
    axis = (1,0,2)[level%3]
    sub = [prove([apply(t,axis,split(deg[axis],side)) for t in tabs],level+1)
           for side in range(2)]
    return sub[0][0]+sub[1][0],sub[0][1]+sub[1][1],max(x[2] for x in sub)

for case,(a,b) in enumerate([(0,4),(4,11),(11,20)]):
    values = [targets(case,F(a*8+(b-a)*i,160),F(j,5),F(14+3*k,20))
              for i,j,k in idx]
    tables = []
    for column in zip(*values):
        tab = dict(zip(idx,column))
        for axis,n in enumerate(deg):
            tab = apply(tab,axis,inverse(n))
        den = lcm(*(x.denominator for x in tab.values()))
        tables.append({k:int(den*x) for k,x in tab.items()})
    print("region",case+1,"leaves, outside, maximum depth",*prove(tables))
