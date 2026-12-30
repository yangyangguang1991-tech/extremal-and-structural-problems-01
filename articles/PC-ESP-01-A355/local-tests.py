"""Independent integer checks for the short doubling orbits. Python 3.10+."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product,combinations
from math import gcd, factorial

@lru_cache(None)
def phi(q):
    a=[-1]+[0]*(q-1)+[1]
    for d in range(1,q):
        if q%d:continue
        b=phi(d)
        c=[0]*(len(a)-len(b)+1)
        for j in reversed(range(len(c))):
            t=c[j]=a[j+len(b)-1]
            for i,x in enumerate(b):a[j+i]-=t*x
        assert not any(a)
        a=c
    return tuple(a)

def residues(k):
    q=(2**k-(-1)**k)//3
    h=phi(q)
    m=len(h)-1
    r=[[int(i==j) for j in range(m)]for i in range(m)]
    for t in range(m,q):
        row=[0]*m
        for j,v in enumerate(h[:-1]):
            if v:
                for u,w in enumerate(r[t-m+j]):row[u]-=v*w
        r.append(row)
    B=1 << 13
    assert k*(q-1)*max(abs(a) for row in r for a in row)<B
    enc=[sum(x<<(13*i) for i,x in enumerate(row))for row in r]
    def term(u,v):
        return sum(enc[(v+j*u)%q]for j in range(pow(u,-1,q)))
    if k<8:
        choices=[[(u,v,term(u,v))for u in [2**i,-2**i] for v in range(q)]for i in range(1,k)]
        n=(k-1)//2
        first={}
        for block in product(*choices[:n]):
            s=1+sum(t[2]for t in block)
            first.setdefault(s,[]).append(block)
        hits=[]
        for block in product(*choices[n:]):
            for prior in first.get(-sum(t[2]for t in block),()):
                hits.append([(1,0)]+[(u%q,v)for u,v,_ in prior+block])
        expected=[]
        if k==6:
            for t in (-1,0,1):
                expected.append([(2**i%q,((2**i-1)*pow(2,-1,q)+t*((1-(-2)**i)//3))%q)for i in range(k)])
        assert sorted(hits)==sorted(expected)
        print("Exact",k,q,len(hits),sorted(hits))
        return
    D,T={8:(5,8),10:(7,16)}[k]
    words=closed=0
    ans=[]
    for ss in product((-1,1),repeat=k):
        choices=[[v for v in range(-D,D+1,2)if (3*v-a+2*b)%T==0] for a,b in zip(ss,ss[1:]+ss[:1])]
        for a in product(*choices):
            words+=1
            if sum(v<<i for i,v in enumerate(a))%q:continue
            closed+=1
            w=c=0
            for i,d in enumerate(a):
                w+=term(2**i,c+2**i*pow(2,-1,q))
                c+=2**i*d
            if not w:ans.append(a)
    assert (words,closed)=={8:(6562,98),10:(1024,4)}[k]
    assert sorted(ans)==sorted(tuple(e*(-1)**i for i in range(k))for e in [-1,1])
    print("Exact",k,q,words,closed,len(ans))

def arc(m,n):
    return sum((F((-1)**j,(2*j+1)*m**(2*j+1))for j in range(n)),F())
S=10**29
P=314159265358979323846264338327
assert P<S*(16*arc(5,26)-4*arc(239,9))<S*(16*arc(5,27)-4*arc(239,8))<P+1
assert F(11,7)**39*S < factorial(39)
@lru_cache(4000)
def sine(a,b):
    a%=b
    a=min(a,b-a)
    x=P*a//b
    y=x*x//S
    t=v=x
    for j in range(1,19):
        t=t*y//(S*2*j*(2*j+1))
        v+=(-1)**j*t
    return max(0,v-96),v+96

def H(a,b):
    if a<=0:return 0
    return 2*sine(a,b)[0]**2//S

def bounds():
    for k,dmax,j in zip(range(8,40,2),[5,7,9,11,13,15,17,21,23,25,27,31,33,35,37,41],[3,4,6,7,9,10,12,13,15,17,19,20,22,24,26,28]):
        q=(2**k-1)//3
        den=[sine(3*q+1,q<<i)for i in range(k)]
        cap=2*S*S//den[1][0]+1
        def U(i,d,b):
            return H(b*q-(d<<i),q<<i)*S//den[i][1]
        largest=0
        for d in range(1,min(80*k,(q-1)//10)+1,2):
            u=H(d,q)*S//den[k-1][1]
            for i in range(2,k-1):
                if u>cap:break
                u+=U(i,d,1)
            if u<=cap:largest=d
        assert largest==dmax
        margin=sum(U(i,largest,3 if i==j else 1)for i in range(2,k))-cap
        assert margin>8*(10**19) and (k<12 or 2**j>3*largest+3)
        print("Bound",k,largest,j,margin)

def short_orbits():
    words=0
    hits=[]
    for k in range(3,32):
        for t in range(5):
            for indices in combinations(range(1,k),t):
                words+=1
                a=1
                for j in indices:a=2**j-a
                m=a
                q=2**k+(-1)**t
                g=gcd(m,q)
                m//=g
                q//=g
                if q<3:continue
                row=[]
                x=m
                for _ in range(k):
                    row.append(x)
                    v=(2*x)%q
                    x=min(v,q-v)
                if x!=m or len(set(row))<k or min(row)!=m or 2*sum(row)>3*q:continue
                assert 2*max(row)<q and gcd(m,q)==1
                hits.append((k,q,m,sum(row)))
    assert words==206364 and len(hits)==len(set(hits))==114
    outside=[r for r in hits if not ((r[2] in (1,3)and abs(r[1]-2**r[0])==1)or(r[2]==1 and abs(3*r[1]-2**r[0])==1))]
    assert outside==[(5,33,5,49)]
    passing={r for r in hits if r[1]!=2**r[0]+1}
    table=set()
    for k in range(3,32):
        n=2**k-1
        table.add((k,n,1,n-1))
        if k>=5:
            if k%2:table.add((k,n,3,3*(n-3)//2))
            q=(2**k-(-1)**k)//3
            table.add((k,q,1,3*(q-1)//2))
    assert passing==table
    print('Short orbits',words,len(hits),len(table),outside)

if __name__=='__main__':
    for k in (5,6,7,8,10):residues(k)
    bounds()
    short_orbits()
