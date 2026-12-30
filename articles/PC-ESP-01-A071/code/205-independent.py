"""Exact second implementation of the scalar comparison for five equal amplitudes. Python 3.10+.
Uses Fraction, the actual vertices of the delta polytope and a different split rule.
No archived certificate or JS code is read. Run without -O.
"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
import json

if not __debug__:
    raise RuntimeError("Run without -O")
I = range(3)
grid = list(product(I, repeat=3))
pairs = list(combinations(I, 2))
counts = Counter()

def values(r, low, t, capped, large):
    a, b, c = r
    v = [r[(i+1)%3]*r[(i+2)%3] for i in I]
    f = [F(1) if i == low else F(1,2) for i in I]
    l = [1+x for x in f]
    q, R = a*b*c, sum(v)
    # Separate the quadratic and linear traces, before collecting coefficients.
    loss = 4*q*q - 4*q - 2*R
    loss += sum((r[i]**2 + 4*q*r[i] + 2*R*r[i])*f[i] for i in I)
    loss += sum(4*q*v[i]*l[i] for i in I)
    loss += sum(v[i]*v[j]*max(l[i], l[j]) for i in I for j in I)
    y = 2*q*q - (1+2*a)*(1+2*b)*(1+2*c)
    y += sum(v[i]**2*(1+2*r[i])*l[i] for i in I)
    y += sum(r[i]**2*f[i]*(1+2*r[(i+1)%3])*(1+2*r[(i+2)%3]) for i in I)
    W = loss + F(3,4)*y
    E = max(3*(1-t), 4-11*t)
    d = E+1
    if large:
        W -= 2*a*b+b*c+4*c*q
    if capped:
        P = (1-t)*(1/t-2)
        assert 2*P <= d
        high, other = [i for i in I if i != low]
        points = [[d if i==high else 0 for i in I], [d-P if i==high else P for i in I]]
    else:
        points = [[d,0,0],[d/2]*3]
    M = F(13,4)*E if t <= F(1,12) else 1/t-2
    # Direct delta vertices. Of A, B, C and (A+B+C)/2, B >= C
    # and (A+B+C)/2 >= A. This avoids the min/max relaxation in JS.
    B = 2*b*c-c*c
    H = 2*b*c-(a-b-c)**2/2
    out = []
    for p in points:
        z = W+E+2*sum(r[i]*(E-p[i]) for i in I)
        if large:
            out.append(z)
            continue
        z += sum(r[i]**2*(d-p[i]) for i in I)
        z += sum(2*r[i]*r[j]*(E-p[i]-p[j]) for i,j in pairs)
        out.extend([z-M*B,z-M*H])
        if p[0]==d:
            extra = z + (a*a-2*a*(b+c))*(1-t/2)/2
    if not (capped or large):
        out.append(extra)
    return out

def rows(data, axis, transform):
    new = [0]*27
    step = 3**(2-axis)
    for k, t in enumerate(grid):
        if t[axis] == 0:
            for i, x in enumerate(transform(*[data[k+j*step] for j in I])):
                new[k+i*step] = x
    return new

def initial(low, t, capped, large):
    table = []
    for x,y,z in grid:
        point = [x+1,y+1,z] if large else [2*x,F(y,2),F(z,2)]
        table.append(values(list(map(F,point)),low,t,capped,large))
    controls = []
    for column in zip(*table):
        data = list(column)
        for i in I:
            if large:
                data = rows(data,i,lambda x,y,z:(x,2*y-(3*x+z)/2,(x-2*y+z)/2))
            else:
                data = rows(data,i,lambda x,y,z:(x,2*y-(x+z)/2,z))
        coeffs = [x*3072 for x in data]
        assert all(x.denominator == 1 for x in coeffs)
        controls.append([int(x) for x in coeffs])
    return controls

def check(low, t, cap):
    v, w = [i for i in I if i != low]
    def visit(lo, hi, polys, factor, depth):
        if any(hi[i]<lo[j] for i,j in pairs):
            counts['empty'] += 1
            return
        gain = F(0)
        x,y = lo[v],hi[w]
        if t and x>y:
            gain = (t/64)*(1+lo[low])**2*(x*y)**2*((1+1/y)**2-(1+1/x)**2)**4
        gain *= factor
        direct = all(min(p)+gain>0 for p in polys[:4])
        cut = not cap and lo[0]>=2*(hi[1]+hi[2]) and min(polys[4])+gain>0
        if direct or cut:
            counts['leaves'] += 1
            counts['maxDepth'] = max(counts['maxDepth'], depth)
            return
        assert depth < 69, (lo,hi,low,t,cap)
        # Cycle a,b,c instead of longest interval. Right child first.
        axis = depth%3
        mid = (lo[axis]+hi[axis])/2
        for side in (1,0):
            left,right = lo.copy(),hi.copy()
            (left if side else right)[axis] = mid
            def bisect(x,y,z):
                u = x+2*y+z
                return (u,2*(y+z),4*z) if side else (4*x,2*(x+y),u)
            visit(left,right,[rows(p,axis,bisect) for p in polys],4*factor,depth+1)
    visit([F(0)]*3,[F(4),F(1),F(1)],initial(low,t,cap,False),3072,0)
    counts['endpoints'] += 1

for low in I:
    for poly in initial(low,F(1,3),False,True):
        assert min(poly)>=0 and poly[0]>0
        counts['shiftedCoefficients'] += len(poly)
    for k in (0,2,3,6):
        check(low,F(k,24),False)
    for k in (6,8):
        check(low,F(k,24),True)
assert counts['endpoints'] == 18
print(json.dumps(dict(counts),sort_keys=True,indent=2))
