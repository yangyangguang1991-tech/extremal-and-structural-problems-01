"""Exact integer certificate for the initial-interval pair probability."""

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

DEN = 10**29
NUM = 70921849584750325396358981347
WITNESS = 180660490005489


def energy(n):
    if n == 0:
        return 0
    q = 1 << (n.bit_length()-1)
    r = n-q
    return q**3 + 6*q*r*r + energy(r)


def check_tree():
    nodes = leaves = depth = 0
    stack = [(1,1,0,6,0)]
    while stack:
        m,A,B,C,j = stack.pop()
        nodes += 1
        assert j <= 47 and m.bit_length() == j+1
        depth = max(depth,j)
        assert energy(m) == A and energy(m+1) == A+B+C+1
        u = DEN*A-NUM*m**3
        v = DEN*B-3*NUM*m*m
        w = DEN*C-3*NUM*m
        z = -NUM
        if min(3*u,3*u+v,3*u+2*v+w,3*(u+v+w+z)) > 0:
            leaves += 1
        else:
            stack.append((2*m,8*A,4*B,2*C,j+1))
            stack.append((2*m+1,8*A+4*B+2*C+1,4*B+4*C,2*C+6,j+1))
    assert (nodes,leaves,depth) == (99,50,47)
    print(nodes,"nodes,",leaves,"terminal intervals, maximum depth",depth)


# Independent reconstruction by summing the high-bit terms for a given prefix.
def by_digits(m):
    a = b = c = 0
    for j in range(m.bit_length()):
        if m & (1<<j):
            y = 1<<j
            r = m % y
            a += y**3 + 6*y*r*r
            b += 12*y*r
            c += 6*y
    return a,b,c


def check_minimum():
    # A second positivity test locates the minimum of a lower quadratic.
    # On 0 <= t <= 1, replace the negative cubic term by its quadratic bound.
    queue = [1]
    visited = 0
    while queue:
        m = queue.pop()
        visited += 1
        assert m.bit_length() <= 64
        a,b,c = by_digits(m)
        u = DEN*a - NUM*m**3
        v = DEN*b - 3*NUM*m*m
        w = DEN*c - NUM*(3*m+1)
        assert u>0
        if u+v+w>0 and (w<=0 or v>=0 or -v>=2*w or 4*w*u>v*v):
            continue
        queue.extend((2*m,2*m+1))
    print("Quadratic check completed on",visited,"nodes.")


def check_samples():
    cases = 0
    for m in range(1,41):
        size = 1 << (m-1).bit_length()
        hits = [sum((t^h) < m for t in range(m)) for h in range(size)]
        assert sum(y**2 for y in hits) == energy(m)
        sums = [0]*m
        for a in range(1,m+1):
            total = 0
            for b in range(1,m+1):
                sums[b-1] += hits[(a-1)^(b-1)]
                total += sums[b-1]
                assert m*m*total >= a*b*energy(m)
                cases += 1
    print(cases,"initial-interval triples checked directly.")


if __name__ == "__main__":
    check_tree()
    check_minimum()
    check_samples()
    e = energy(WITNESS)
    assert e == by_digits(WITNESS)[0]
    assert NUM*WITNESS**3 < DEN*e < (NUM+1)*WITNESS**3
    print("Witness", WITNESS, "has energy", e)
    print(f"0.{NUM} < infimum < 0.{NUM+1}")
