"""Exact sign tests for the diagonal and tail comparisons."""
from fractions import Fraction as Q
from math import comb
import json
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
def interp(f):
    # Newton interpolation from integers 0,...,8 in y-1.
    row=[Q(f(Q(1+i))) for i in range(9)]
    p=[Q(0)]*9
    basis=[Q(1)]
    for i in range(9):
        for j,x in enumerate(basis):
            p[j]+=row[0]*x
        row=[b-a for a,b in zip(row,row[1:])]
        basis=[(a-i*b)/(i+1) for a,b in zip([Q(0)]+basis,basis+[Q(0)])]
    for i in [Q(21,17),Q(3),Q(97),Q(1),Q(6,5)]:
        assert sum(v*(i-1)**j for j,v in enumerate(p))==f(i)
    return p

def test(name,fun):
    def polynomial(y):
        v,w=fun(y)
        return v*(v-14*w)**3-y*y*(14+8*y+y*y)**3*w**4
    pos=interp(lambda y:fun(y)[0]-14*fun(y)[1])
    assert min(pos)>=0 and pos[0]>0
    p=interp(polynomial)
    # Tail x=y-1 >= 1.
    tail=[sum(p[k]*comb(k,j) for k in range(j,9)) for j in range(9)]
    assert min(tail)>0
    # Bernstein on x in [0,1]; de Casteljau at the midpoint.
    controls=[sum(p[k]*Q(comb(j,k),comb(8,k)) for k in range(j+1)) for j in range(9)]
    def visit(row,h):
        if min(row)>0:return 1,h,min(row)
        assert h<30
        l,r=[],[]
        while row:
            l.append(row[0])
            r.append(row[-1])
            row=[(x+y)/2 for x,y in zip(row,row[1:])]
        a,b,c=visit(l,h+1)
        d,e,f=visit(r[::-1],h+1)
        return a+d,max(b,e),min(c,f)
    leaves,depth,minimum=visit(controls,0)
    return dict(case=name,leaves=leaves,depth=depth,minimum=str(minimum),
                shiftedMinimum=str(min(tail)))
def tail(y,t):
    w=Q(5001,5000)*t
    z=Q(1937,1000)-2*t
    d=14-Q(141,5)*t*t
    return (d-Q(1,12))*(6+y*y)-14*(1+6*w*w+4*w*z)-8*w*z*y,z*z
T=Q(1,5)
u=Q(5001,5000)
assert 56**2*Q(4,3)**5/7<44**2
assert (14+112*T*T)/7+4<7
assert Q(4,3)**4+121*T*T<9
assert Q(11,2)-98*4*T**4>4
assert 1+6*T**6<=u*u
assert 56*3*T**6+28*u*u+Q(14,12)*u**4*T*T<Q(141,5)
assert 56*(u*T)**3<Q(1,2)
assert u*(Q(1936,1000)+3*T**9+Q(7,4)*T**5)<Q(1937,1000)
assert 14>2*Q(1936,1000)**2
assert Q(7,4)**2>3 and 20*14*3*T**8<Q(1,2)
assert 1474<=(Q(1936,1000)-2*T)**2/T**4<1475
res=[test('global',lambda y:(Q(320943,100000)*(6+y*y),1))]
for t in [Q(0),T]:
    res.append(test('t='+str(t),lambda y:tail(y,t)))
print(json.dumps(dict(comparisons=res,rank=1475),indent=2))
