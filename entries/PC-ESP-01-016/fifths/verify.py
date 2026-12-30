"""Independent rational check. Run with Python 3.9 or later, without -O."""
from fractions import Fraction as Q
from math import isqrt, comb

if not __debug__:
    raise RuntimeError("Enable Python assertions.")

# On substituting z=R(1+it)/(1-it), clear the denominator in
# |g(z)|^2-h^2. Use the Sturm sequence on the whole real line.
def circle(n, radius, height):
    def prod(a, b):
        p = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                p[i+j] += x*y
        return p

    def reduce_poly(p):
        while p and not p[-1]:
            p.pop()
        return p

    m = n-1
    f = [Q(0)]*n
    for j in range(n):
        v = [comb(n, j+1)*(-radius)**j]
        for k in range(m):
            v = prod(v, [1, 1 if k < j else -1])
        f = [x+y for x, y in zip(f, v)]
    f2 = prod(f, [x*(-1)**j for j, x in enumerate(f)])
    p = [f2[j]*(-1)**(j//2) - (height**2*comb(m, j//2) if j % 2 == 0 else 0)
         for j in range(2*m+1)]
    assert all(x == 0 for x in p[1::2])
    assert p[0] > 0 and p[-1] > 0
    seq = [p, [j*p[j] for j in range(1, len(p))]]
    while True:
        a, b = seq[-2][:], seq[-1]
        while len(a) >= len(b):
            c = a[-1]/b[-1]
            for j in range(len(b)):
                a[j-len(b)] -= c*b[j]
            reduce_poly(a)
        if not a:
            break
        seq.append([-x for x in a])

    def variations(sign):
        s = [v[-1]*sign**(len(v)-1) > 0 for v in seq]
        return sum(x != y for x, y in zip(s, s[1:]))
    assert variations(1) == variations(-1)
    print("circle", n, radius, height, "real zeros", 0)


def up(x, k):
    """Strictly enclose a square or fourth root on a rational lattice."""
    assert x >= 0 and k in (2, 4)
    d = 2**38
    a = isqrt((x.numerator*d**k)//x.denominator)
    h = Q((isqrt(a) if k == 4 else a)+1, d)
    assert (h-1/Q(d))**k <= x < h**k
    return h


def test(n, scale=Q(1)):
    m, r = n-1, n-2
    counts = [0, 0, 0]
    limit = Q(199, 200)

    def box(a, c, d, level):
        U = 1-a-c
        if U < 0 or U-2*d > r*(c+d):
            counts[0] += 1
            return
        t = scale*(a+d)*up(a+d, 4)
        L = scale*(c+d)*up(c+d, 4)
        if (n == 4 and t <= Q(8, 25)) or (n == 5 and t <= Q(1, 5)):
            counts[0] += 1
            return
        E = scale*U*up(min(U, c+d), 4)
        if (t+L)*(t+E/r)**r < Q(1, n**r):
            counts[0] += 1
            return
        A = min(scale*Q(9, 10), t+L+E)
        J = n**m*L*(scale*(U/r)*up(U/r, 4))**r
        H = [comb(r, j)*(E/r)**j for j in range(r+1)] + [0]
        C = [0, 0]+[Q(n**j, comb(n, j))*(H[j]+(t+L)*H[j-1]+t*L*H[j-2])
                     for j in range(2, n)]
        end = min(C[2], A*A)

        # Bound each expression using a tangent to the quadratic
        # penalty. For 0 <= lam <= 1 replace the positive part
        # by lam times its argument and complete the square.
        def envelope(v, w):
            if not v:
                return Q(0)
            lam = Q(1) if w <= 0 else min(Q(1), r*v/(2*up(w, 2)))
            return lam*w/r+r*v*v/(4*lam)

        def proves(l, h):
            counts[2] += 1
            y = up(h, 2)
            z = min(C[m], y**m)
            w = A*A-Q(2*r, m)*l
            value = A*A+sum(max(0, A-Q(m-j, m))*min(y**j, C[j]) for j in range(2, m))
            return value+min(n*t*J+envelope(z, w), J+envelope(z+J, w)) < limit

        if proves(Q(0), end) or (level >= 3 and all(
                proves(k*end/9, (k+1)*end/9) for k in range(9))):
            counts[1] += 1
            return
        if level >= 6 and all(proves(k*end/45, (k+1)*end/45) for k in range(45)):
            counts[1] += 1
            return
        assert level < 14, (n, a, c, d)
        for aa in (a, a+d/2):
            for cc in (c, c+d/2):
                box(aa, cc, d/2, level+1)

    box(Q(0), Q(0), Q(1), 0)
    print("degree", n, "excluded", counts[0], "bounded", counts[1],
          "intervals tested", counts[2], flush=True)


if __name__ == "__main__":
    circle(4, Q(4, 5), Q(11, 10))
    circle(4, Q(32, 25), Q(1, 3))
    circle(5, Q(1), Q(2, 3))
    assert Q(64)**4 < Q(11, 10)**4*3**15
    assert Q(27, 100)**5 < Q(1, 5)**4
    assert 64**4*Q(73, 300)**15 < Q(1, 3)**4
    assert Q(625, 4**5) < Q(2, 3)
    for degree in range(4, 17):
        test(degree)

    scale = Q(1001, 1000)
    assert (Q(64)*scale**3)**4 < Q(11, 10)**4*3**15
    assert Q(27, 100)**5 < (Q(1, 5)/scale)**4
    assert (64*scale**3)**4*Q(73, 300)**15 < Q(1, 3)**4
    assert Q(625, 4**5)*scale**4 < Q(2, 3)
    print("Concentration scale", scale, flush=True)
    for degree in range(4, 17):
        test(degree, scale)
