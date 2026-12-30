"""Relative precision tests for the centered dyadic construction. Python 3.10+."""
from itertools import product
from collections import Counter

def k(n):
    return [0,0,0,2,2,4][n] if n<6 else (n+1)//2+k((n+1)//2)

def minimum(n):
    if n==1:
        return 1
    if n==2 or n%2:
        return k(n)
    odd=n//(n & -n)
    return k(n)+1+(odd in (1,5))

class Ball:
    def __init__(self,c,d,m,kind):
        self.c,self.d,self.m,self.kind=c,d,m,kind
        self.a=[int(kind=='center')]*m
        self.b=[1]*m
    def actual(self,n):
        a,b=([self.c+(x<<self.d) for x in r] for r in (self.a,self.b))
        if self.kind=='pair':
            return (a+[-x for x in (b if n%2 else a)],b+[-x for x in (a if n%2 else b)])
        return a,b

def build(n,h):
    if n in (1,3,5) and (n==1 or h==n-1):
        yield Ball(0,h-1,1,'center')
        if n>1:
            yield Ball(1,1,h,'fixed')
        return
    if n==2 and h<3:
        assert h!=1
        yield Ball(0,h//2,2,'squares')
        return
    def ordinary(n,h,c,d):
        if h==0 or n==1:
            assert h>=0 and n in (1,2,4)
            yield Ball(c,d+h,n,'pair')
            return
        r=4 if (n,h)==(5,4) else (n+1)//2
        yield from ordinary(r,h-r,c,d+1)
        yield from ordinary(n-r,h-n+r,c+(1<<d),d+1)
    e=2 if n<=5 and n!=4 else 2*((n+2)//4)
    if n>e:
        for x in build(n-e,h-(n-e)):
            x.c*=2
            x.d+=1
            yield x
    yield from ordinary(e//2,h-3*(e//2),1,2)

def poly(xs):
    out=[1]
    for x in xs:
        out=[u-x*v for u,v in zip([0]+out,out+[0])]
    return out

def square_root(z,mod):
    assert z%8==1
    x=1
    for j in range(3,mod.bit_length()-1):
        if (x*x-z)&(1<<j):
            x+=1<<(j-1)
    assert (x*x-z)%mod==0
    return x

def offsets():
    for r in (0,1):
        for i,j in product(range(4),repeat=2):
            def roots(t,s):
                u=t+2*(s%2)
                return [t,t+2,u,u+4*(s//2)]
            yield roots(r,i),roots(1-r,j)
quartics=list(offsets())

def correct(D,outside,h,unit,t,mod):
    m,d,c=D.m,D.d,D.c
    factors=[]
    cost=d*m+(D.kind=='center')
    for x in outside:
        y=c-x
        e=(y & -y).bit_length()-1
        assert 0<=e<d or (D.kind=='center' and 0<=e<=d)
        cost+=e
        factors.append(((y>>e)%mod,0 if D.kind=='center' else 1<<(d-e)))
    assert cost==h
    def ext(z,der=False):
        w,b=1,0
        for a,q in factors:
            r=a+q*z
            if der:
                b=(b*r+q*w)%mod
            w=w*r%mod
        inv=pow(w,-1,mod)
        return -unit*b*inv*inv%mod if der else unit*inv%mod
    if D.kind=='center':
        a=-ext(0)
        return [a],[-a]
    if D.kind=='squares':
        if ext(0)%4==1:
            r=0 if ext(1)%8==1 else 2
            z=(r*r+ext(D.b[0] | 1))%mod
            s=square_root(z,mod)
        else:
            s=0 if (-ext(0))%8==1 else 2
            r=square_root((s*s-ext(s))%mod,mod)
        return [r,-r],[s,-s]
    if D.kind=='fixed':
        if m==2:
            a=[0,ext(-1)-1]
        else:
            sign=1 if ext(0)%4==1 else -1
            def image(z):
                return z if sign==1 else -1-z
            for r in [0,2]:
                x=-1-2*r
                q=pow(x,-1,mod)
                z=image(-1-r)
                w,wd=ext(z),sign*ext(z,True)
                L=(2*x-q*q*(wd-2*w*q))%mod
                K=(x*x+3*w*q*q-wd*q)%mod
                assert L%4==2
                if K%8==0:
                    break
            assert K%8==0
            u=0
            for _ in range(mod.bit_length().bit_length()):
                u=(u-(u*u-(L//2)*u+K//4)*pow(2*u-L//2,-1,mod))%mod
            assert (2*u*(L-2*u)-K)%mod==0
            a=list(map(image,[r,r,r+2*u,r+L-2*u]))
        return a,[-1-v for v in a]
    P=1<<t
    if m==1:
        return [0],[ext(D.b[0])]
    # Retain only powers below t since each slope has a factor of two.
    F=[1]
    for a,q in factors:
        F=[(a*v+q*u)%P for u,v in zip([0]+F,F+[0])][:t]
    def check(a,b):
        g=poly(b)[:-1]
        f=[(x-y)%P for x,y in zip(poly(a),g)]
        y=[0]*m
        for v in reversed(F):
            s=y.pop()
            y=[(l+v*r-s*z)%P for l,r,z in zip([0]+y,f,g)]
        return y==[unit%P]+[0]*(m-1)
    if t==3 and m==4:
        return next((a,b) for a,b in quartics if check(a,b))
    if t==3:
        return next(([0,i],[1,j]) for i in range(0,8,2) for j in range(1,8,2)
                    if check([0,i],[1,j]))
    def choices(v):
        for i in (0,1):
            for j in range(m//2):
                a=v[:]
                a[0]+=i*(P//2)+j*(P//4)
                a[1]-=j*(P//4)
                yield a
    return next((a,b) for a in choices(D.a) for b in choices(D.b) if check(a,b))

def witness(n,h,unit):
    balls=list(build(n,h))
    prec=h+13
    for t in [3,3,3]+list(range(4,prec+1)):
        A=[v for D in balls for v in D.actual(n)[0]]
        start=0
        updates=[]
        for D in balls:
            updates.append(correct(D,A[:start]+A[start+D.m:],h,unit,t,1<<(prec+3)))
            start+=D.m*(1+(D.kind=='pair'))
        for D,(a,b) in zip(balls,updates):
            D.a,D.b=a,b
    a,b=([v for D in balls for v in D.actual(n)[j]] for j in (0,1))
    assert len(a)==len(b)==n
    if n%2:
        assert Counter(b)==Counter(-x for x in a)
    else:
        assert all(Counter(r)==Counter(-x for x in r) for r in (a,b))
    return a,b

# The constructor above is the one distributed with the article.
# The verifier reconstructs signed elementary coefficients from powers.
def newton(L):
    ps=[len(L)]+[sum(x**j for x in L) for j in range(1,len(L)+1)]
    c=[1]
    for j in range(1,len(L)+1):
        v=-sum(c[j-k]*ps[k] for k in range(1,j+1))
        u,t=divmod(v,j)
        assert t==0
        c.append(u)
    return c

def start(n):
    if n<=2:return 2-n
    v=0
    j=n
    while j>5:
        j=(j+1)//2
        v+=j
    v+={3:2,4:2,5:4}[j]
    if n%2==0:
        m=n
        while m%2==0:m//=2
        v+=1+(m==1 or m==5)
    return v

def main():
    cases=0
    bits=[]
    for n in range(1,41):
        assert start(n)==minimum(n)
        for h in range(start(n),start(n)+3):
            if (n,h)==(2,1):continue
            for u in [1,3,5,7]:
                a,b=witness(n,h,u)
                assert len(a)==len(b)==n
                if n%2:
                    assert sorted(a)==sorted(-x for x in b)
                else:
                    assert all(sorted(L)==sorted(-x for x in L) for L in [a,b])
                d=[x-y for x,y in zip(newton(a),newton(b))]
                d[-1]-=u<<h
                assert all(v%(2**(h+13))==0 for v in d)
                cases+=1
                bits.append(h+13)
    print('Pairs verified from integer powers',cases)
    print('Precision range',min(bits),max(bits))
    assert (cases,min(bits),max(bits))==(476,13,56)
if __name__=='__main__':main()
