"""Exact checks for weak Schur numbers. Standard library, Python 3.10 or later."""
from fractions import Fraction
from math import ceil

def choose2(x):
    return x * (x - 1) // 2

def number(s):
    if s < 5:
        return (9, 24, 52)[s - 2]
    # Maximize over every possible b instead of rounding the vertex.
    t = choose2(s + 1)
    return max(t + (s - 1) * (t + s) + choose2(s - 1),
               max(choose2(b + 1) + (s - b) * (t + s * b)
                   + choose2(s - b) for b in range(1, s + 1)))

def prefix(s):
    n = number(s)
    t = choose2(s + 1)
    if s == 2:
        return {1, 2, 4, 8}
    if s < 5:
        return set(range(1, t)) | set(range(n - choose2(s), n))
    return set(range(2, t + s)) | set(range(n - t + 1, n))

def sums(points, s, n):
    mask = (1 << (n + 1)) - 1
    x = [1] + [0] * s
    for j in points:
        x = [1] + [(old | (lower << j)) & mask for lower, old in zip(x, x[1:])]
    return x[s]

def check_lower(s):
    n = number(s)
    red = prefix(s)
    assert red <= set(range(1, n))
    for a in [red, set(range(1, n)) - red]:
        assert sums(a, s, n) & sum(1 << j for j in a) == 0

def tree(s):
    # Rebuild all layers after a batch of forced assignments.
    n = number(s)
    domain = set(range(1, n + 1))
    todo = [({1}, set())]
    visits = 0
    while todo:
        left, right = todo.pop()
        visits += 1
        while not left & right:
            x = sums(left, s, n)
            y = sums(right, s, n)
            if x & y:
                break
            ll = left | {j for j in domain if (y >> j) & 1}
            rr = right | {j for j in domain if (x >> j) & 1}
            if len(ll) + len(rr) == len(left) + len(right):
                free = domain - left - right
                if not free:
                    raise ValueError((s, left, right))
                a = {min(free)}
                todo.extend(((left | a, right), (left, right | a)))
                break
            left, right = ll, rr
    return visits

def middle():
    tally = [0, 0, 0]
    worst_low = worst_high = (10**9, 0, 0)
    for s in range(8, 501):
        t = choose2(s + 1)
        n = number(s)
        r = s // 4
        assert n == max(s*t + choose2(s) + (s - 1)**2,
                         choose2(r+1) + (s-r)*(t+s*r) + choose2(s-r))
        for b in range(2, s + 1):
            m, L, a = s-b, t+s*b, s+1+b
            Q = choose2(b+1) + m*L + choose2(m) + L + s - 1 - n
            if (m + 1)*L + s*a <= n:
                tally[0] += 1
            elif m >= 1 and Q <= 0:
                tally[1] += 1
            else:
                assert m >= 2 and Q >= 1
                u = max(0, ceil(Fraction(Q, m)) - m)
                d = (s+1)//2
                low = Fraction(n-L-s+1, s) - a - m - d - 3
                high = (b*L-choose2(b+1)-choose2(m)-Fraction((b+2)*(Q-1), m-1))/s - u - d - 4
                worst_low = min(worst_low, (low, s, b))
                worst_high = min(worst_high, (high, s, b))
                assert min(low, high) >= 0
                tally[2] += 1
    print('Dispositions', *tally)
    print('Least left slack, s, b', *worst_low)
    print('Least right slack, s, b', *worst_high)
    assert tally == [105351, 6404, 12974]

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    middle()
    for s in range(2, 13):
        check_lower(s)
        print('Lower coloring checked', s, number(s)-1)
    for s in range(2, 9):
        print('Exhausted', s, number(s), tree(s))
