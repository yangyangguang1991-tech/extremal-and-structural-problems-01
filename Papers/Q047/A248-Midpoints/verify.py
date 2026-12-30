"""Exact midpoint and segment computations for the four-qubit endpoint pair.

Run under CPython 3.11 or newer. The only scalar complex values are pairs
of small integers. No transcendental evaluation or tolerance test is used.
"""
from collections import Counter
from itertools import product

roots = (1, 1j, -1, -1j)
V = (0,-1,-1,2,0,-1,1,0,-1,0,0,1,-1,0,2,3)
U = (0,1,1,2,0,1,1,2,1,2,2,3,1,2,2,3)
D = tuple((y-x)//2 for x,y in zip(V,U))
H = tuple(x+d for x,d in zip(V,D))
assert all(2*h == x+y for x,y,h in zip(V,U,H))
W1 = (0,0,0,2,2,0,0,0,2,0,0,0,0,0,0,2)
W2 = (0,-2,-2,-2,-2,-2,0,2,0,2,-2,-2,-2,-2,0,-2)
assert all((x+y+z-u)%4 == 0 for x,y,z,u in zip(V,W1,W2,U))

# X, Y, Z in site order. The last three entries describe the support
# normal, offset and number of negative pairs at the displayed midpoint.
rows = [(8,0,0,3,0,1), (9,14,1,11,0,1), (1,14,0,8,0,1),
        (12,0,0,1,0,1), (13,6,1,9,0,1), (1,6,0,8,0,1),
        (6,0,0,14,1,3), (7,2,1,6,0,1), (1,2,0,8,0,1),
        (2,1,0,12,0,1), (3,1,3,4,1,1), (1,0,0,8,0,1)]

def phase(h,m,n,l,z):
    return roots[(l+2*(n&z).bit_count()+h[z]-h[z^m])%4]

def coefficients(B,W,row):
    m,n,l=row[:3]
    values=Counter()
    for z in range(16):
        values[W[z]-W[z^m]]+=phase(B,m,n,l,z)
    return {k:v for k,v in values.items() if v!=0}

def verify_masks():
    for j,row in enumerate(rows):
        m,n,l,a,b,neg=row
        support=set()
        negatives=0
        for z in range(16):
            if z>(z^m):
                continue
            w=phase(H,m,n,l,z)
            assert w.conjugate()==phase(H,m,n,l,z^m)
            if w.imag==0:
                support.update((z,z^m))
                negatives+=(w==-1)
        assert negatives==neg and len(support)==8
        assert support=={z for z in range(16) if (a&z).bit_count()%2==b}
        sign=-1 if j==6 else 1
        assert coefficients(V,D,row)=={-1:2j*sign,1:-2j*sign}
        assert coefficients(V,W1,row)=={}
        assert coefficients(tuple(x+y for x,y in zip(V,W1)),W2,row)=={}
    print("All 12 supports, signed counts and three segment identities agree.")

def observables(table):
    # Apply H to the last qubit and the three CNOT gates in time order.
    # This procedure does not use the conjugated observables in rows.
    source=[roots[k%4] for k in table]
    y=[None]*16
    for z in range(16):
        j=z
        for bit in (1,2,4):
            if j&bit:
                j^=bit<<1
        y[j]=source[z&14]+(-1 if z&1 else 1)*source[(z&14)+1]
    assert sum(q.real*q.real+q.imag*q.imag for q in y)==32
    ans=[]
    for bit in (8,4,2,1):
        dot=0j
        diff=0
        for j in range(16):
            if j&bit:
                continue
            a,b=y[j],y[j|bit]
            dot+=a.conjugate()*b
            diff+=(a.conjugate()*a-b.conjugate()*b).real
        ans.extend((2*dot.real,2*dot.imag,diff))
    assert all(int(v)==v for v in ans)
    return tuple(map(int,ans))

def degree_two(s):
    # Boolean coefficients by inversion on the subset lattice.
    coeff=list(s)
    for m in (1,2,4,8):
        for z in range(16):
            if z&m:
                coeff[z]^=coeff[z^m]
    return not any(c and z.bit_count()>2 for z,c in enumerate(coeff))

def enumerate_midpoints():
    histogram=Counter()
    for tail in product((0,1),repeat=15):
        s=(0,)+tail
        h=tuple(x+2*y for x,y in zip(H,s))
        val=observables(h)
        # Independent signed comparison for every row including Y.
        pred=[2*sum(phase(h,*row[:3],z) for z in range(16)) for row in rows]
        assert all(x==y for x,y in zip(pred,val))
        assert any(abs(val[i])==8 for i in (2,6,7))
        regular=len(set(map(abs,val)))==1
        assert regular==degree_two(s)
        histogram[sum(abs(x)==8 for x in val)]+=1
    assert sum(histogram.values())==32768 and histogram[12]==1024
    assert observables(V)==observables(U)==(0,)*12
    print("Components of absolute value 1/4 and number of midpoints")
    for k in sorted(histogram):
        print(k,histogram[k])
    print("Regular midpoints",histogram[12])
    print("Zero-radius midpoints",histogram[0])

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without optimization so that assertions are active.")
    verify_masks()
    enumerate_midpoints()
