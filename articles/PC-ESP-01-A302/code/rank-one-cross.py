"""Independent rational checks of the density and sign polynomials."""
from fractions import Fraction as F
from itertools import product
from math import comb

def require(condition):
    if not condition:
        raise ArithmeticError("failed rational identity or unresolved box")

def density():
    coeff = ((10,18,18,8),(24,66,68,28),(18,62,70,28),(4,16,20,8))
    for R, T in product(range(4),range(5)):
        u, h = 1+R, F(T,1+T)
        z = u/(1-h)**2
        # u = z - 2 K + K^2/z with K fixed in the derivative.
        K = z*h
        du = 1-h*h
        # d/du of log density ratio including the change of variable.
        derivative = 1+F(1,1+2*u)+((K-F(1,2))/(z+F(1,2))-1)/du-2*h*h/z/du**2
        factor = (1+2*u)*(1+2*u*(1+T)**2)*u*(1+2*T)**2
        require(derivative*factor == sum(a*R**i*T**(j+1) for i,row in enumerate(coeff) for j,a in enumerate(row)))

def power_coefficients(values):
    # Newton forward differences at consecutive integers.
    out = [0]*7
    basis = [F(1)]
    for j in range(7):
        for i,a in enumerate(basis):
            out[i] += a*values[0]
        values = [b-a for a,b in zip(values,values[1:])]
        basis = [(a-j*b)/(j+1) for a,b in zip([F(0)]+basis,basis+[F(0)])]
    return out

def point(i,j,k):
    r,h,lam = F(5*i,4),F(j),F(k,2)
    a = r*h
    x = h+a/2
    def sample(z):
        t = F(z,z+1)
        H = 1-lam*t*t
        g = (1-lam*t*a)/H
        gp = lam*(2*t*g-a)/H
        M = t*t*(1-t*t)
        N = (2*t-4*t**3)*a-2*x+2*h*t*t
        P = h*h-2*h*t*a+(5*t*t-1)*a*a/4
        return (z+1)**6*H**2*(P+N*g+M*(a*gp-g*g))
    d = power_coefficients([sample(z) for z in range(7)])
    require(d[0] == x*(x-a-2))
    require(d[1] == 6*d[0]+2*a*(1+x*lam-h))
    tail = (1-lam)*(h-a)**2+3*a*(lam*a-1)
    require(d[6] == (1-lam)*tail)
    return (*d[2:6],tail,4*(1-lam)*(1-lam*h)-lam*lam*a)

def transform(values,axis,part=None):
    out = [0]*27
    d = 3**(2-axis)
    for i in range(27):
        if i//d%3:
            continue
        a,b,c = values[i],values[i+d],values[i+2*d]
        if part is None:
            row = (2*a,4*b-a-c,2*c)
        else:
            # Blossom of the quadratic on [part/3, (part+1)/3].
            def blossom(j,k):
                return (3-j)*(3-k)*a+((3-j)*k+(3-k)*j)*b+j*k*c
            row = (blossom(part,part),blossom(part,part+1),blossom(part+1,part+1))
        out[i],out[i+d],out[i+2*d] = row
    return out

def prove(table,depth=0):
    if max(table[5]) < 0 or all(max(a)<=0 or min(b)>0 for a,b in zip(table[:4],table[1:5])):
        return 1,depth
    require(depth<42)
    res = [prove([transform(row,depth%3,part) for row in table],depth+1) for part in range(3)]
    return sum(row[0] for row in res),max(row[1] for row in res)

def main():
    density()
    rows = zip(*(point(*ijk) for ijk in product(range(3),repeat=3)))
    table = []
    for values in rows:
        scaled = [v*256 for v in values]
        require(all(v.denominator==1 for v in scaled))
        row = [int(v) for v in scaled]
        for axis in range(3):
            row = transform(row,axis)
        table.append(row)
    leaves,depth = prove(table)
    print("density grid 20, Newton interpolation at 27 points, ternary leaves",leaves,"maximum depth",depth)
if __name__ == "__main__":
    main()
