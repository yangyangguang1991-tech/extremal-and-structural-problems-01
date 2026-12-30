"""Finite rational inequalities for stationary scaled heights."""
from fractions import Fraction as F
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

S = 10**10

def down(x):
    return F((x*S)//1,S)

def up(x):
    return -down(-x)

def parameters(l,P,L,H):
    e = H**2
    g = up(F(1,3)-L*L/45+2*e**2/945)
    g0 = down(F(1,3)-e/45)
    a = up(e*g/l)
    assert a < F(1,2)
    D = up(g/(1-a))
    V = up(D*e/l)
    assert D*H < 1
    K = F(0)
    for _ in range(9):
        K = down(g0-(1-K*L)**2/4)
    assert 0 < K <= D
    T = V
    for _ in range(6):
        T = min(T,up(max(V**2,e*((1+T+K*e/l)*g-K)/(2*l))))
    return e,g,g0,a,D,V,K,T

def local(l,P,L,H):
    e,g,g0,a,D,V,K,T = parameters(l,P,L,H)
    c = F(19,50)
    r = 4*c*c*T
    A = 2*c*V/(1-r)
    J = T-T*T/(3*(1+T+V))
    assert 0 <= r < 1 and 0 <= A < 1
    def cost(d):
        return (1+T+d*e/l)*g-d+d*max(0,V-T/(1+V))
    assert cost(K) >= cost(D) >= 0
    M = c*c*cost(K)/(2*l*(1-r))
    assert 4*M*e < 1 and F(1,180)-e/945 > F(51,10000)
    def margin(d):
        B = d*e/l
        v = 1/(1+T+B+B*B/3)
        sec = d*(v/(1+P)-F(1,2)+l*v*v*B/(2*(1+P)**2))
        R = (J*(g-d/(1+T+V))+2*d*T/(1+T)**2)/4
        pos = c*d*(1-A*A/6)*(1-4*M*e)/(1+r/3)
        neg = c*c/2*(cost(d)/(1-r)+d*d/(l*(1-r)**2))
        assert pos > neg
        gain = F(389,1000)*(pos-neg)+F(18,1000)*pos
        return sec+gain/(1+e*gain/2)-R+F(51,10000)*L*L
    return min(margin(K),margin(D))

def near():
    mesh = 500
    result = []
    count = 0
    for i,j in [(100,115),(115,120),(120,123),(123,124),(124,125)]:
        pair = []
        for k in range(46*mesh//100):
            v = local(F(i,100),F(j,100),F(k,mesh),F(k+1,mesh))
            pair.append((v,k))
            count += 1
        z,at = min(pair)
        print("local",i,j,len(pair),at,z*10**9//1)
        result.append(z)
    assert min(result)>0
    print("local cells",count)

from functools import lru_cache

@lru_cache(None)
def exponential(x):
    assert 0 <= x <= 4
    u = z = F(1)
    for i in range(1,26):
        u *= x/i
        z += u
    return down(z),up(z+u*x/(26-x))

def disk(L,H):
    C = down(F(1037,1000)*(1-1/exponential(2*L)[0]))
    t = down(2*H/(exponential(2*H)[1]-1))
    return C,t

def box(l,P,L,H):
    C,t = disk(L,H)
    if C*(1+t*t) > 1:
        return [1]
    if H > F(5,4) and H-L > F(1,1000):
        return None
    e,g,g0,a,D,V,K,T = parameters(l,P,L,H)
    base = down(K*L**2/(P*(1+T)))
    def classify(m,n):
        al = down(1/exponential(4*n)[1])
        b = down(1-1/exponential(4*m)[0])
        assert 0 < b < 1 and al > 0
        def impossible(r,s,h):
            A,B = 1-C*r, 1-C*b*s
            return min(A,B) < 0 or C*C*b*h*h>A*B
        r,s,h = 1+t*t,1,t
        if impossible(r,s,h):
            return 2
        tail = up(2*P*(a*a+2*n*n))
        U = max(0,down(L*L*g0-P*n-tail/2))
        X = down(t-F(1,2)+t*t/2+U)
        if X < 0:
            return 0
        rho = down((1-T)/(1+T))
        z = down(t+al*(1+2*m)*rho)
        r,s,h = r+X*X,s+z*z,h+X*z
        if impossible(r,s,h):
            return 3
        if 2*V >= 1:
            return 0
        W = up(1/(1-4*V*V))
        excess = down((1+t)*rho-6*T*W-2*n*W*W)
        X3 = down(t-F(2,3)+t*(t-F(1,2))+t**3/6+(2+t)*U-tail)
        if min(excess,X3)<0:
            return 0
        z3 = down(X+al*(1+2*m)*excess)
        if impossible(r+X3*X3,s+z3*z3,h+X3*z3):
            return 4
        return 0
    # The two-row test is independent of an upper endpoint.
    cap = F(1,2)
    assert base < cap and classify(cap,cap)==2
    def cover(m,n,depth):
        row = classify(m,n)
        if row:
            return [row]
        if not depth:
            return None
        center = (m+n)/2
        u = cover(m,center,depth-1)
        if not u:
            return None
        v = cover(center,n,depth-1)
        return u+v if v else None
    return cover(base,cap,13)

def middle():
    total = Counter()
    pending = [(F(1),F(5,4),F(i,100),F(i+1,100),0) for i in range(46,180)]
    while pending:
        l,P,L,H,d = pending.pop()
        answer = box(l,P,L,H)
        if answer:
            total.update(answer)
        else:
            assert d < 13, (l,P,L,H,d)
            if (P-l)>30*(H-L):
                p = (l+P)/2
                pending.extend([(l,p,L,H,d+1),(p,P,L,H,d+1)])
            else:
                u = (L+H)/2
                pending.extend([(l,P,L,u,d+1),(l,P,u,H,d+1)])
    print("boxes by row count",sorted(total.items()))
    assert disk(F(9,5),F(9,5))[0] > 1
    print("upper tail starts at 9/5")

if __name__=="__main__":
    near()
    middle()
