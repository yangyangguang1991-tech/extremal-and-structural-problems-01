"""Integer bounds for maximally entangled states of arbitrary Schmidt rank.
No third-party modules are needed. Run with CPython 3.11 or newer.
"""
from math import isqrt
from bisect import bisect_left
from collections import Counter
S=64000
S2=S*S
cuts=[720,730,735,740,743,745,747,748,749,750,751,752,753,754,755,757,760,765,770,780,790,800,810,820,830,840,850,875,900,925,950,975,1000]
def need(b):
    if not b:raise ArithmeticError("comparison failed")
def numerator(F):
    # m runs through the adjacent closed subintervals of [0,F/S].
    best=0
    for i in range(F):
        second=min(i+1,S-i,2*F-isqrt(i*(4*F-i)))
        v=min((i+1)*S,(i+1)**2+(S-i)*second)
        u=max(0,2*i-S)**2
        outside=min(S2//2,S2-u)
        value=(outside-u)*S2+(S2+u-outside)*v
        if value>best:best=value
    return best
def cubes(n):
    # Extend the lower-dimensional cube on each high face.
    square=cube=0
    l=1
    while l<=n:
        if n&l:
            cube+=l**4+14*l*square
            square+=l**3+6*l*(n%l)**2
        l*=2
    return cube
def rank_test(bounds):
    tree=[(1,1)]
    depths=Counter()
    while tree:
        a,p=tree.pop()
        b=a+1
        f=max((1000*p+a-1)//a,(1000*b+2*p-1)//(2*p))
        R=bounds[bisect_left(cuts,f)]
        if 50*R*b**4<=83*cubes(a)*S2**2:
            depths[p.bit_length()-1]+=1
        else:
            need(p<2**32)
            tree.extend([(2*a,2*p),(2*a+1,2*p)])
    depth=max(depths)
    need(sum(c*2**(depth-j) for j,c in depths.items())==2**depth)
    print("rank leaves",sum(depths.values()),"depth",depth)
def old_test(x,y):
    tree=[(1,1)]
    depths=Counter()
    half=0
    while tree:
        a,p=tree.pop()
        b=a+1
        if 2*p*p>=a*b:top,den=2*p-a,a
        else:top,den=b-p,p
        t,d=top**2,den**2
        if 2*t<=d:t,d=1,2
        if y*b**4*(d*d-t*(d-t))<=x*d*d*cubes(a):
            depths[p.bit_length()-1]+=1
            half+=(2*t==d)
        else:
            need(p<2**32)
            tree.extend([(2*a,2*p),(2*a+1,2*p)])
    depth=max(depths)
    need(sum(c*2**(depth-j) for j,c in depths.items())==2**depth)
    return sum(depths.values()),half,depth
def direct(r):
    # Count the images of the basepoint and the three neighboring vertices.
    return sum(1 for a in range(r) for b in range(r) for c in range(r) if a^b^c<r
                  for d in range(r) if max(a^b^d,a^c^d,b^c^d)<r)
if __name__=='__main__':
    need(S%1000==0 and cuts==sorted(set(cuts)) and cuts[-1]==1000)
    for r in range(1,25):need(cubes(r)==direct(r))
    for r,q in [(43,64),(689,1024)]:
        u=q-r
        need(1000*(2*q*r**4+3*r**5+u**3*r**2+2*u**5)>1899*5*q*cubes(r))
    print("direct ranks",24,"scope values",cubes(43),cubes(689))
    a=179844069
    need(cubes(a)==455008928643454880630089019579769)
    need(172435160*4*cubes(a)<3*a**4*10**8<=172435161*4*cubes(a))
    old=old_test(172435161,10**8)
    need(old==(39283,39277,29))
    small=old_test(4311,2500)
    need(small[0]==611 and small[2]==17)
    print("original",old,small)
    bounds=[numerator(S*u//1000) for u in cuts]
    print("overlap intervals",len(cuts),"mass intervals",sum(S*u//1000 for u in cuts))
    rank_test(bounds)
    print("purity ratio at most 83/50")
