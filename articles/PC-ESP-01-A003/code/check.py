"""Integer checks for selected Ehrhart identities. No geometry library is needed."""
import json
from math import comb
from fractions import Fraction as Q

def check(ok):
    if not ok:
        raise ArithmeticError("coefficient test failed")

def diff(v):
    return [b-a for a, b in zip(v, v[1:])]

def polynomial(v, n):
    for _ in range(n+1):
        v = diff(v)
    return bool(v) and not any(v)

def count(n, p, h, k, mode):
    # Count by exact cost in one horizontal layer. The other axes have unit cost.
    D = p-1
    total = 0
    for r in range(D*k, -1, -p):
        line = [1]*(r+1)
        for axis in range(n-1):
            if axis == n-2 and mode:
                check(h < n-1)
                if mode == 1:
                    # One nonnegative coordinate of cost x/3.
                    line = [a + 3*sum(line[:b]) for b,a in enumerate(line)]
                else:
                    # One signed coordinate of cost D*abs(x).
                    line = [a + 2*sum(line[b-i] for i in range(D,b+1,D)) for b,a in enumerate(line)]
            else:
                line = [a*(1+k*(axis<h))+sum(line[:b]) for b,a in enumerate(line)]
        total += line[-1]
    return total

def interpolate(values, p, r):
    # Ordinary powers, by Lagrange interpolation on a residue class.
    xs = list(range(r,len(values),p))
    ans = [Q(0)]*len(xs)
    for x in xs:
        a = [Q(values[x])]
        for y in xs:
            if x == y:
                continue
            a = [(u-y*v)/(x-y) for u,v in zip([Q(0)]+a,a+[Q(0)])]
        ans = [v+u for u,v in zip(ans,a)]
    return ans

def cap_tests():
    tests = 0
    for n in range(2,5):
        for p in range(2,6):
            K = (n+1)*p
            row = {(h,j): [count(n,p,h,k,j) for k in range(K)]
                   for h in range(n) for j in range(3 if h<n-1 else 1)}
            for h in range(n-1):
                v = [sum((row[h,0][k],row[h,1][k],2*row[h,2][k])) for k in range(K)]
                check(polynomial(v,n))
            for i in range(n):
                a = [sum((-1)**(i-h)*comb(i,h)*row[h,0][k] for h in range(i+1))
                     for k in range(K)]
                c = [interpolate(a,p,r) for r in range(p)]
                for j in range(n+1):
                    if j != i:
                        check(len(set(x[j] for x in c))==1)
                check(all(any(c[u][i]!=c[(u+d)%p][i] for u in range(p)) for d in range(1,p)))
                tests += 1
    return tests

if __name__ == "__main__":
    print(json.dumps(dict(period_cases=cap_tests())))
