"""Exact finite checks for dense boundaries and sparse block interiors."""
from fractions import Fraction as F

cases = rows = terms = 0
for W in range(2,10):
    K = 2
    while 2**K < 3**W:
        K += 2
    for a in (2*K+2*W+4, 2*K+2*W+6):
        q = 3*2**a-1
        L = a*W
        base = {i for i in range(L+1) if i%2 == 0 or i<a or i%a<=K or i%a>=a-K}
        assert len(base)==(W+1)*a//2+(W-1)*K+1
        assert all(pow(2,j,q) not in (1,q-1) for j in range(1,L+2))
        for pad in range(W+1):
            slots = sorted(set(range(L)) - base)
            added = slots[:pad] if a%4 else slots[-pad:] if pad else []
            X = base.union(added)
            assert len(X) == len(base)+pad
            for t in X:
                # Enumerate all retained dyadic and mixed ratios directly.
                # Distinct layers lead to distinct indices when K < a.
                dest = set()
                total = 0
                for i in range(W+1):
                    for d in range(K+1):
                        y = t-a*i+d
                        if y not in X or y == t:
                            continue
                        assert y not in dest
                        dest.add(y)
                        assert (3**i*pow(2,d+t,q)-pow(2,y,q))%q==0
                        total += 3**(W-i)*2**(K-d)
                assert total >= (3**W-1)*2**K-3**W
                terms+=len(dest)
                rows+=1
            cases+=1
print("systems", cases, "rows", rows, "distinct terms within rows", terms)

# With at most g-2 of the g labels 3*2**d, only the two least
# expensive losses can fit. The successor and two further labels
# are forced by the remaining budget.
pairs=0
for W in range(1,61):
    L=(3**W).bit_length()+2
    assert 3*F(2**L,128*3**W) < F(1,3)
    for g in range(2,L+1):
        credit = F(2) + F(3*2**g,128*3**W)
        assert F(6+1,3)>credit and F(6,3)<=credit
        assert F(2+8,3)>credit and F(2+4+8,3)>credit
        assert 2+F(1,2)>credit
        pairs+=1
print("gap budgets",pairs)
