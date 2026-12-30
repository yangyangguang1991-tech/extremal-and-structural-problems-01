"""Independent integer verification. Python 3.11 or newer, standard library only."""
from math import comb, prod, gcd
from collections import Counter


def cells(n):
    # Each integer triple represents x + y*a + z*b. No reduction modulo an order.
    row = []
    for j in range(n):
        k = n-1-j
        s, t = ((j-k, 0), (k, 1), (-j, -1))[(j-1) % 3]
        row.append((s, t, int(j == 0)-int(k == 0)))
    while row:
        yield from row
        row = [(x+u, y+v, z+w) for (x,y,z),(u,v,w) in zip(row, row[1:])]


def moment(e, d):
    points = range(1, d+4)
    result = Counter()
    # The common denominator of the interpolation weights is 6^(d+2)*(d+2)!.
    for i in points:
        weight = (-1)**(i-1)*comb(d+2,i-1)*prod(6*j+1+e for j in points if j != i)
        for (x,y,z), times in Counter(cells(6*i+e)).items():
            for j in range(d+1 if y else 1):
                v = weight*times*comb(d,j)*y**j
                for k in range(d-j+1 if z else 1):
                    result[j,k] += v*comb(d-j,k)*x**(d-j-k)*z**k
    return {key:t for key,t in result.items() if t}


def eliminate(e, d):
    c = moment(e, d)
    w = Counter()
    if e:
        for (j,k), t in c.items():
            for i in range(j+1):
                w[d-j+k+2*i] += t*12**(d-j)*comb(j,i)*(-6)**i
    else:
        # Multiply each summand by 6^d and reduce with b^2 = 2b + 1/6.
        r, s = Counter(), Counter()
        for (j,k), t in c.items():
            u,v = t*6**d, 0
            for i in range(k):
                assert v % 6 == 0
                u,v = v//6, u+2*v
            r[j] += u
            s[j] += v
        for i in range(d+1):
            for j in range(d+1):
                w[i+j] += 6*r[i]*r[j]+12*r[i]*s[j]-s[i]*s[j]
    nz = [i for i in w if w[i]]
    alpha = min(nz) if e else 0
    return [w[i] for i in range(max(nz), alpha-1, -1)]


def determinant(f, g):
    m,n = len(f)-1, len(g)-1
    a = [[0]*i+f+[0]*(n-1-i) for i in range(n)]
    a.extend([0]*i+g+[0]*(m-1-i) for i in range(m))
    prev = 1
    for k in range(m+n-1):
        q = next((i for i in range(k, m+n) if a[i][k]), None)
        if q is None:
            return 0
        a[k],a[q] = a[q],a[k]
        u = a[k][k]
        for i in range(k+1,m+n):
            for j in range(k+1,m+n):
                h, z = divmod(a[i][j]*u-a[i][k]*a[k][j], prev)
                assert z == 0
                a[i][j] = h
        prev = u
    return abs(a[-1][-1])


def prime_check(e):
    f, g, h = (eliminate(e, d) for d in (4,6,8))
    div = gcd(determinant(f,g), determinant(f,h))
    assert div > 0
    for p in (2,3,5,7):
        while div % p == 0:
            div //= p
    print("Parity", e, "remaining divisor", div)
    assert div == (13 if not e else 1)


def defects(m, n, a, b):
    # Use the closed form for each cell, with both endpoint corrections included.
    h = [-n*(n+1)//(2*m)]*m
    for i in range(n):
        for j in range(n-i):
            k = n-i-1-j
            v = (j-k, k-i+a, i-j-a)[(k-j)%3]
            v = (-v if i%2 else v)+b*((j==0)-(k==0))
            h[v % m] += 1
    return h


def finite(m, n):
    found = []
    for a in range(m):
        for b in range(m):
            if m == 49 and ((a%7,b%7) not in ((6,1),(3,1)) or (n%6 and a%7==3)):
                continue
            c = defects(m,n,a,b)
            d = defects(m,n+6*m,a,b)
            # Solve all scalar linear constraints as intersections of sets.
            root = set()
            possible = True
            for x,y in zip(c,d):
                if x == y:
                    if x:
                        possible = False
                elif x % (x-y) or x//(x-y) < 0:
                    possible = False
                else:
                    root.add(x//(x-y))
            if possible and len(root) < 2:
                assert not root
                found.append((a,b))
    print(m, n, found, flush=True)
    assert found == ([(3,1),(6,1)] if m == 7 and n == 6 else [(6,1)] if m == 7 else [])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    prime_check(0)
    prime_check(3)
    for m in (5,7,13,49):
        for n in range(3,6*m,3):
            if (n+1)%m == 0:
                finite(m,n)
