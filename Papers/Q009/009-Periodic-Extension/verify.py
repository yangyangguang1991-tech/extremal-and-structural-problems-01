"""Steinhaus arrays. Direct checks by adjacent sums, using only the standard library."""

from itertools import product
from math import lcm


def factors(m):
    if m <= 1 or not m % 2:
        raise ValueError("The modulus must be odd and greater than one.")
    p = 3
    while p * p <= m:
        if not m % p:
            b = 1
            while not m % p:
                b *= p
                m //= p
            yield p, b
        p += 2
    if m != 1:
        yield m, m


def construct(m, w, boundary=False):
    """Return a full period of row zero, for small examples."""
    r = len(w)
    if r == 0:
        raise ValueError("Give at least one letter.")
    fac = list(factors(m))
    parts = []
    period = 1
    for p, b in fac:
        R = p - 1
        while R < r or (not boundary and R == r) or any(R % q == 0 for q, _ in fac if q > p):
            R = p * (R + 1) - 1
        if R > r:
            v = [0] * R
            for j, x in enumerate(w):
                v[j + 1] = (x - j - v[j]) % b
            u = [(x + v[(a + 1) % R]) % b for a, x in enumerate(v)]
        else:
            u = [(x - j) % b for j, x in enumerate(w)]
        k = m // b
        parts.append((k * pow(k, -1, b), u))
        period = lcm(period, R * b)
    row = [sum(c * (a + u[a % len(u)]) for c, u in parts) % m for a in range(period)]
    if row[:r] != [x % m for x in w]:
        raise ArithmeticError("Failed prefix check.")
    return row


def seed(r, m):
    # Lin, Theorem S1, u=0, j+k=r-1, r congruent to 1 modulo 3.
    return [(j - k, k, -j)[j % 3] % m for j, k in enumerate(reversed(range(r)))]


def step(row, m):
    return [(a + b) % m for a, b in zip(row, row[1:])]


def triangle(row, m):
    counts = [0] * m
    while row:
        for a in row:
            counts[a] += 1
        row = step(row, m)
    return counts


def check(m, w, target, boundary=False):
    block = construct(m, w, boundary)
    P = len(block)
    assert P == target and P % m == 0
    skip = int(boundary)
    rows = [block]
    for _ in range(P + skip):
        a = rows[-1]
        rows.append(step(a + a[:1], m))
    assert rows[skip] == rows[skip + P]

    def test(line):
        c = [0] * m
        for a in line:
            c[a] += 1
        assert c == [P // m] * m

    for row in rows:
        test(row)
    for j in range(P):
        test(rows[i + skip][j] for i in range(P))
        test(rows[i + skip][(j - i) % P] for i in range(P))

    # A separate finite, non-cyclic computation adds one diagonal at a time.
    # Keep the unscaled integral discrepancies m*C_d(n)-T_n for all d.
    counts = [0] * m
    edge = []
    saved = []
    for n in range(2 * P + 1):
        if n:
            edge = [block[(n - 1) % P]] + edge
            for i in range(1, n):
                edge[i] = (edge[i] + edge[i - 1]) % m
            for c in edge:
                counts[c] += 1
        delta = tuple(m * t - n * (n + 1) // 2 for t in counts)
        if n < P:
            saved.append(delta)
        else:
            assert delta == saved[n % P]
    if not boundary:
        assert not any(saved[P - 1])
    return any(saved[P - 1])


def main():
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    for w in product(range(3), repeat=4):
        check(3, w, 24)
    print("Strict: all 81 prefixes of length 4 modulo 3, P=24")
    for m, P in ((9, 72), (15, 120), (21, 168), (45, 360), (63, 504), (105, 840)):
        check(m, [2, 0, 1], P)
        print(f"Strict: modulus {m}, P={P}, all three directions and all initial discrepancies")
    assert check(3, [0, 0], 6, True)
    print("Boundary: modulus 3, prefix 0 0, side 5 unbalanced")
    for m, r, P in ((17, 16, 272), (125, 124, 15500)):
        w = seed(r, m)
        assert triangle(w, m) == [r * (r + 1) // (2 * m)] * m
        x = construct(m, w, True)
        assert len(x) == P
        print(f"Boundary: modulus {m}, balanced seed {r}, constructed P={P}")
        if m == 17:
            check(m, w, P, True)
            assert triangle((x + x)[:288], m) == [2448] * m
            print("Side 288: each residue occurs 2448 times")



def projected_nullity(p,N,r):
    """Eliminate the cyclic matrix of (I+S)^N-I after fixing r zeros."""
    from math import comb
    coeff=[comb(N,t)%p for t in range(N)]
    # The last term S^N cancels the subtracted identity on a cyclic word.
    nz=[(j,v) for j,v in enumerate(coeff) if v]
    pivots={}
    for i in range(N):
        row={(i+j)%N:a for j,a in nz if (i+j)%N>=r}
        while row:
            j=min(row)
            if j not in pivots:
                u=pow(row[j],-1,p)
                pivots[j]={k:v*u%p for k,v in row.items()}
                break
            c=row[j]
            for k,v in pivots[j].items():
                t=(row.get(k,0)-c*v)%p
                if t:row[k]=t
                else:row.pop(k,None)
    return N-r-len(pivots)


def check_periods():
    for p,m,q,r in [(3,3,3,1),(3,3,9,7),(3,9,9,7),(5,5,25,21),(7,7,49,43)]:
        assert q-p<r<=q-2 and m*(q-r-2)<=r
        for s in range(r,q-1):
            assert projected_nullity(p,m*s,r)==0
        check(m,[0]*r,m*(q-1))
        print("Least period",m,r,m*(q-1),"smaller sizes excluded",q-1-r)


if __name__ == "__main__":
    main()
    check_periods()
