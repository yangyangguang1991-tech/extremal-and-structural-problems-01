"""Recount the two-triangle cap by monotone hulls and even lattice points."""
import json
from fractions import Fraction as Q

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def chain(points):
    out=[]
    for v in points:
        while len(out)>=2 and cross(out[-2],out[-1],v)<=0:
            out.pop()
        out.append(v)
    return out

def layer(k,z):
    points=sorted(set((3*z*a+(2*k-3*z)*c,3*z*b+(2*k-3*z)*d)
                      for a,b in ((0,0),(1,0),(0,1))
                      for c,d in ((0,0),(3,1),(1,4))))
    hull=chain(points)[:-1]+chain(reversed(points))[:-1]
    edges=list(zip(hull,hull[1:]+hull[:1]))
    return sum(all(cross(u,v,(x,y))>=0 for u,v in edges)
               for x in range(0,max(a for a,b in points)+1,2)
               for y in range(0,max(b for a,b in points)+1,2))

v=[sum(layer(k,z) for z in range(2*k//3+1)) for k in range(1,13)]
if v!=[8,34,92,184,338,558,831,1218,1705,2255,2980,3839]:
    raise ArithmeticError(v)
w=[a-Q(17,9)*k**3-(Q(23,6)-Q(2*k%3,6))*k*k for k,a in enumerate(v,1)]
if any(w[i+6]-2*w[i+3]+w[i] for i in range(6)):
    raise ArithmeticError("quadratic or cubic coefficient failed")
print(json.dumps(dict(counts=v)))
