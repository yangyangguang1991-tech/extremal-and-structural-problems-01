from itertools import product
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            r[i+j]+=u*v
    return r
def triple(t):
    a=[1]
    for v in t:
        a=mul(a,[-v,1])
    return a
def mod(a,b):
    a=a[:]
    while len(a)>=len(b):
        q=a[-1]; j=len(a)-len(b)
        for i,u in enumerate(b):
            a[i+j]-=q*u
        a.pop()
    return a
data=set()
for x in product(range(3),repeat=3):
    _,R,ms,_=triple(x)
    S=-ms
    f=[1]
    for q in x:
        f=mul(f,[1-3*q,3])
    for l,m in product(range(9),range(3)):
        a=mul(f,[1+3*l+9*m,9*l+54*m,81*m])
        for y in product(range(3),repeat=3):
            g=triple(y)
            _,Q,mt,_=g
            T=-mt
            v=mod(a,g)
            assert v[1]%81==9*((1-2*S+l+3*(R+l+2*m-Q))%9)
            assert v[2]%81==27*((1-S+T)%3)
            for c in range(9):
                assert (v[0]-1-3*c)%27==3*((l-S-c+3*(m-l*S+R))%9)
                if (1-l+2*c)%3==0 and S%3==(-1-l)%3 and T%3==(S-1)%3:
                    if (R+Q-(1-l+2*c)//3-l-2*l*S)%3==0:
                        assert any(len(set(z))>1 and sum(z)%3 for z in (x,y))
                        data.add((l,m,c))
assert data=={(l,m,c) for l,m,c in product(range(9),range(3),range(9)) if (1-l+2*c)%3==0}
print('scaled triple parameter classes',len(data))
def near(n):
    if n<=3: return False
    m=(n+2)//3
    b=m
    while b%3==0:b//=3
    return (b==1 and m>=9 and 3*m-n==1) or near(m)
print('excluded sizes through 250',[n for n in range(2,251) if near(n)])
for n in range(2,100000):
    d=1
    while d<n:d*=3
    x=d-n
    assert near(n)==any(a<=x<2*a and d>=a*27 for a in [3**j for j in range(11)])
print('exception recursion through 99999')