"""Check the interval proof with one multiplier shared by the high columns.

Use CPython 3.12 without optimization. The calculation is independent of
the field size. It does not enumerate matrices, finite fields or point sets.
"""
from itertools import combinations
from math import comb


def trial(a, b, h, e, alpha):
    n = a-1
    P = [b*j + max(j-3, 0)**2//4 - (j == n) for j in range(n+1)]
    D = P[-1]
    assert P[0] == 0 and min(P[j+1]-P[j] for j in range(n)) >= b
    u = sum(y-j < b for j,y in enumerate(h,1))
    cols = list(h[:u])
    flag = [int(j == alpha) for j in range(1,u+1)]
    reserved = None
    if u == a:
        if cols[-1] == b+n:
            reserved = cols.pop()
            flag.pop()
        else:
            reserved = cols.pop(0)
            flag.pop(0)
    v = len(cols)
    power = {} if reserved is None else {reserved:D}
    if v < 3:
        for j, y in enumerate(cols):
            power[y] = 0 if j == 0 else b-2+flag[0]
    else:
        J = sum(y <= b+2 for y in cols)
        T = J-2
        assert T >= 1
        z = b-3-e+sum(flag[T-1:T+2])
        ptr = -e
        for j in (T,T+1,T+2):
            power[cols[j-1]] = ptr
            ptr += b+j-3+flag[j-1]-T+1
        holes = []
        for c in range(3,v):
            if b+c in cols:
                power[b+c] = P[c-1]+z
            else:
                holes.append(c)
        assert len(holes) == T-1
        for j,c in enumerate(holes,1):
            before_next = P[c]+z+T-j
            power[cols[j-1]] = before_next-1-(b+j-3+flag[j-1])
    assert set(power) == set(h[:u])
    grouped = {y for y in power if 3 <= y-b <= a-2}
    if grouped:
        offsets = {power[y]-P[y-b-1] for y in grouped}
        assert len(offsets) == 1 and 0 <= min(offsets) <= D-P[a-3]
    segments = []
    for j,y in enumerate(h[:u],1):
        low = P[max(0,y-b-1)] - e*int(y <= b)
        assert low <= power[y] <= D
        if e:
            assert b-(y-1)+low >= 0
        left = power[y]+b-y+j
        right = power[y]+b+j-3+int(alpha == j)
        assert left >= 0
        if u < n:
            assert right < P[u]
        if u == n:
            assert right <= D-e
        for other,l,r in segments:
            if max(l,left) <= min(r,right):
                assert y in grouped and other in grouped
                assert power[y]-power[other] >= b
        segments.append((y,left,right))


def main():
    count = 0
    for a,b in [(6,6),(6,9),(7,7),(7,9),(8,8)]:
        cases = 0
        for h in combinations(range(1,a+b+1),a):
            for e in (0,1):
                for alpha in range(a+1):
                    trial(a,b,h,e,alpha)
                    cases += 1
        assert cases == comb(a+b,a)*2*(a+1)
        print("All nonpivot choices",a,b,cases)
        count += cases
    print("Full pattern checks",count)
    # Check every possible suffix of high nonpivots at the rightmost
    # possible low positions. No low position is moved to the right in
    # an actual pattern with that suffix.
    count = 0
    for a in range(6,14):
        for b in (a, 2*a+11):
            for u in range(a+1):
                for length in range(min(u,a-3)+1):
                    for high in combinations(range(3,a),length):
                        J = u-length
                        if any(c >= J+j for j,c in enumerate(high,1)):
                            continue
                        t = max(1,J-2)
                        h = [b+j-t for j in range(1,J+1)]
                        h += [b+c for c in high]
                        h += [b+j for j in range(u+1,a+1)]
                        assert h == sorted(set(h)) and len(h) == a
                        for e in (0,1):
                            for alpha in range(u+1):
                                trial(a,b,h,e,alpha)
                                count += 1
    print("Additional suffix checks",count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
