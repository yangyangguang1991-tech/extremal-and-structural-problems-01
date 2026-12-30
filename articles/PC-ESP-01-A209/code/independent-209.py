"""Project onto the monomial span over Q and solve all residue systems."""
from flint import fmpq_mat as M
from math import comb
for n,m,d in [(12,3,6),(30,3,14),(60,3,29),(90,3,45),(120,3,60),
              (60,5,19),(90,5,28),(120,5,38),(100,7,24),(120,11,21)]:
    V=M([[x**j for j in range(d+1)] for x in range(n+1)])
    H=V.transpose()
    K=V*(H*V).solve(H)
    assert K==K.transpose() and K*V==V
    for c in range(m):
        I=list(range(c,n+1,m))
        R=M([[K[x,y] for y in I] for x in range(n+1)])
        z=M([[R[x,y] for y in range(len(I))] for x in I]).solve(M([[(-1)**x] for x in I]))
        h=R*z
        W=[1-(-1)**x*h[x,0] for x in range(n+1)]
        assert min(W)>=0 and all(W[x]==0 for x in I)
        for s in range(n-d):
            assert sum(comb(d+1,j)*W[s+j] for j in range(d+2))==2**(d+1)
    print(n,m,n-d-1,m)
