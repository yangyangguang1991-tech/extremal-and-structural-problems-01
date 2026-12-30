"""Direct four-site amplitudes for all phase midpoints and a Jacobian minor."""
from itertools import product
from fractions import Fraction

def must(condition):
    if not condition:
        raise ArithmeticError("certificate mismatch")

# All complex arithmetic is on Gaussian integers, absolute value below 2**12.
powers = (1,1j,-1,-1j)
F = [0,0,0,3,0,0,1,0,0,0,0,2,0,1,3,3]
D = [0,1,1,1,0,1,0,0,1,0,0,1,1,1,1,0]
V = [(v-d)%4 for v,d in zip(F,D)]
U = [max(0,bin(i).count("1")-1)+int(i!=0 and not i&4) for i in range(16)]
must(all((u-v)%2==0 for u,v in zip(U,V)))

def uniform(table):
    y = []
    for b in range(16):
        k = (b^(b<<1))&14
        y.append(powers[table[k]%4]+(-1)**(b&1)*powers[table[k+1]%4])
    for m in (8,4,2,1):
        c,z = 0,0
        for i in range(16):
            if i&m:
                continue
            a,d = y[i],y[i+m]
            c += a.conjugate()*d
            z += (a.conjugate()*a-d.conjugate()*d).real
        if c or z:
            return False
    return True

must(uniform(U) and uniform(V))
base = [(u+v)//2 for u,v in zip(U,V)]
tested = hits = 0
for signs in product((0,2),repeat=15):
    t = [v+s for v,s in zip(base,(0,*signs))]
    tested += 1
    hits += int(uniform(t))
must(tested==32768 and hits==0)
print("Fixed endpoints: both uniform. Midpoint lifts:",tested,"uniform lifts:",hits)

masks = [(8,0,0),(9,14,1),(1,14,0),(12,0,0),(13,6,1),(1,6,0),
         (6,0,0),(7,2,1),(1,2,0),(2,1,0),(3,1,3),(1,0,0)]
signs = [1,-1,-1,1,1,1,1,-1,1,1,1,1]
cols = [1,2,3,4,5,6,7,10,11,12,15]
R = [[-sign*int(powers[(phase+2*bin(h&j).count("1")+F[j]-F[j^m])%4].imag)
      for j in cols] for sign,(m,h,phase) in zip(signs,masks)]
A = [[Fraction(a-b) for a,b in zip(row,R[0])] for row in R[1:]]
det = 1
for j in range(11):
    i = next(i for i in range(j,11) if A[i][j])
    if i!=j:
        det = -det
        A[i],A[j] = A[j],A[i]
    det *= A[j][j]
    for i in range(j+1,11):
        r = A[i][j]/A[j][j]
        A[i] = [a-r*b for a,b in zip(A[i],A[j])]
must(det==-224)
print("Signed difference minor:",det)
