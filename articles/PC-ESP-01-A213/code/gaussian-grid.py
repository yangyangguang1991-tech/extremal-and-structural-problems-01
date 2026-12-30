"""Exact certificates for the Gaussian on an infinite translated lattice."""
from math import lcm
from itertools import combinations, count
import sys
from fractions import Fraction as F

def polynomial(roots):
    a=[1]
    for r in roots:
        a=[v-r*w for v,w in zip([0]+a, a+[0])]
    return a

def at(f,x):
    y=0
    for a in reversed(f):
        y=y*x+a
    return y

class Lattice:
    def __init__(self,variance,shift):
        if variance<=0:
            raise ValueError("variance must be positive")
        self.scale=lcm(variance.denominator,shift.denominator)
        self.offset=int((shift%1)*self.scale)
        self.v=int(variance*self.scale**2)
        self.moments=[1,0]

    def point(self,j):
        return self.offset+self.scale*j

    def moment(self,j):
        while len(self.moments)<=j:
            n=len(self.moments)
            self.moments.extend([(n-1)*self.v*self.moments[-2],0])
        return self.moments[j]

    def expected(self,f):
        return sum(t*self.moment(i) for i,t in enumerate(f))

    def weights(self,indices,k):
        points=[self.point(j) for j in indices]
        assert 1<=len(set(points))==len(points)<=k+1
        weights=[]
        for x in points:
            p=polynomial(y for y in points if y!=x)
            w=F(self.expected(p),at(p,x))
            if w<0:
                return None
            weights.append(w)
        if all(sum(w*x**j for x,w in zip(points,weights))==self.moment(j) for j in range(k+1)):
            return weights

    def excludes(self,starts,k):
        assert 0<2*len(starts)<=k
        assert all(b-a>=2 for a,b in zip(starts,starts[1:]))
        roots=[j+d for j in starts for d in (0,1)]
        x=self.expected(polynomial(self.point(j) for j in roots))
        return x<0 or (x==0 and self.weights(roots,k) is None)

    def decide(self,k):
        if k<0:
            raise ValueError("degree must be nonnegative")
        for R in count(1):
            for r in range(1,min(k//2,R)+1):
                # The shifts remove the spacing restriction on starting indices.
                for a in combinations(range(-R,R-r+1),r):
                    pairs=tuple(t+i for i,t in enumerate(a))
                    if self.excludes(pairs,k):
                        return False,pairs
            for a in combinations(range(-R,R+1),k+1):
                w=self.weights(a,k)
                if w is not None:
                    return True,(a,w)

    def order(self):
        for k in count(1):
            ok,witness=self.decide(k)
            if not ok:
                return k-1,witness

# Each row is a pair of candidate witnesses. All conditions are checked below.
cases=[
    ("1/3","0",3,(-2, 0),(-2, -1, 0, 1)),
    ("1/3","1/3",1,(-1,),(-1, 0)),
    ("1/3","1/2",1,(-1,),(-1, 0)),
    ("1/2","0",3,(-2, 0),(-2, -1, 0, 1)),
    ("1/2","1/3",3,(-1, 1),(-3, -1, 0, 3)),
    ("1/2","1/2",3,(-1,),(-1,0)),
    ("2/3","0",7,(-6, -2, 0, 2),(-4, -3, -2, -1, 0, 1, 2, 3)),
    ("2/3","1/3",5,(-3, -1, 1),(-3, -2, -1, 0, 1, 2)),
    ("2/3","1/2",5,(-3, -1, 1),(-3, -2, -1, 0, 1, 2)),
    ("3/4","0",7,(-5, -2, 0, 2),(-4, -3, -2, -1, 0, 1, 2, 3)),
    ("3/4","1/3",5,(-3, -1, 1),(-3, -2, -1, 0, 1, 2)),
    ("3/4","1/2",5,(-3, -1, 1),(-3, -2, -1, 0, 1, 2)),
    ("1","0",11,(-6, -4, -2, 0, 2, 4),(-6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5)),
    ("1","1/3",11,(-5, -3, -1, 1, 3, 5),(-8, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 8)),
    ("1","1/2",13,(-8, -5, -3, -1, 1, 3, 5),(-11, -10, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 10)),
]
if __name__=="__main__":
    if len(sys.argv)==1:
        for sd,shift,k,starts,support in cases:
            L=Lattice(F(sd)**2,F(shift))
            assert L.weights(support,k) is not None and L.excludes(starts,k+1)
            if k<=3:
                assert L.order()[0]==k
            print("sd",sd,"shift",shift,"exact order",k)
    elif len(sys.argv)==3:
        L=Lattice(F(sys.argv[1]),F(sys.argv[2]))
        k,pairs=L.order()
        print("exact order",k,"obstruction pair starts",pairs)
        print("indices and weights",L.decide(k)[1])
    else:
        raise SystemExit("usage: python gaussian-grid.py [variance shift]")
