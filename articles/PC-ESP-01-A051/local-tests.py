"""Exact positive-coefficient tests after a fractional linear substitution."""
from fractions import Fraction as Q
from math import comb

def require(ok):
    if not ok:
        raise ValueError("Comparison failed")

def add(*rows):
    return [sum(row[k] for row in rows if k<len(row)) for k in range(max(map(len,rows)))]
def mul(*rows):
    p=[1]
    for row in rows:
        u=[0]*(len(p)+len(row)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(row):
                u[i+j]+=x*y
        p=u
    return p
def transfer(p,a,b):
    # Multiply P((a+b*s)/(1+s)) by (1+s)^degree, or translate by a.
    n=len(p)-1
    return add(*(mul([x],*([[a,1 if b is None else b]]*i),*([[1,1]]*(0 if b is None else n-i))) for i,x in enumerate(p)))
def compare(V,Z):
    B=add(V,[-14*Z])
    require(min(transfer(B,1,None))>0)
    r=[14,8,1]
    P=add(mul(V,B,B,B),mul([0,0,-Z**4],r,r,r))
    require(min(transfer(P,2,None))>0)
    stack=[(Q(1),Q(2),0)]
    intervals=[]
    while stack:
        a,b,l=stack.pop()
        if min(transfer(P,a,b))>0:
            intervals.append((a,b,l))
        else:
            require(l<20)
            stack.extend([(a,(a+b)/2,l+1),((a+b)/2,b,l+1)])
    require(sum(b-a for a,b,l in intervals)==1)
    print("Closed intervals",len(intervals),"max depth",max(l for a,b,l in intervals))
    return P

def trace():
    p=compare(mul([Q("3.20943")],[6,0,1]),1)
    P=compare([78,0,13],4)
    require(transfer(P,1,None)==[786873,-482424,435516,3371032,4374494,2691736,1005996,220296,28305])
    require(482424**2<4*786873*435516)

def tails():
    a=Q("1.0002")
    T=Q(1,5)
    require(a*(Q("1.936")+3*T**9+Q(7,4)*T**5)<Q("1.937"))
    require(168*T**6+Q(7,6)*a**4*T**2+28*a*a<Q("28.2"))
    require(a*a>1+6*T**6 and 56*(T*a)**3<Q(1,2))
    require((14+84*Q(4,3)*T*T)/7<=Q("2.64") and 56**2*Q(4,3)**5/7<=44**2)
    require((Q("1.936")-2*T)**2/T**4==Q("1474.56"))
    for t in [0,T]:
        w=a*t
        z=Q("1.937")-2*t
        d=14-Q("28.2")*t*t-Q(1,12)
        compare([6*d-14*(1+6*w*w+4*w*z),-8*w*z,d],z*z)
    for r,m,v in [(1407,3674011,Q(1040404954210564,693670632926900)),(1475,3766146,Q(44737920250249,29132042315365))]:
        s=range(100001,100000+r-1)
        S=sum(j*j for j in s)
        H,R=S+m*m,S-m*m
        w=[5*H,R]+[2*m*j for j in reversed(s)]
        require(len(w)==r and all(x>y>0 for x,y in zip(w,w[1:])))
        require(sum(x*x for x in w[1:])==H*H and Q(sum(w[1:]),25*H)==v)
        print(r,H,R,v)
if __name__=="__main__":
    trace()
    tails()
