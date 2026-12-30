"""Check small sums, short cycles and the exceptional row. Run with assertions enabled."""
from itertools import combinations
if not __debug__:raise RuntimeError("Run with assertions enabled")
from math import gcd
from fractions import Fraction as Q
from math import factorial
def check(ok):
    if not ok:raise ValueError('test failed')
M=10**8
def rows(q):
    X=[x for x in range(1,(q+1)//2)if gcd(x,q)==1]
    W={x:{} for x in X}
    for x in X:
        b=pow(x,-1,q)
        for y in X:
            if x==y:W[x][y]=0;continue
            r=min(b*y%q,(-b*y)%q)
            t=3*q*q*M
            u=r*(3*q*q-5*r*r)
            W[x][y]=(t+u-1)//u
    return X,W
def investigate(q):
    X,W=rows(q)
    totals=[0,0]
    hit=[]
    def visit(r,V,B):
        if len(V)>=3:
            totals[1]+=1
            if B:totals[0]+=1
            if all(sum(W[x][v] for v in V)>=M for x in V):
                hit.append((q,V))
        for i in range(r,len(X)):
            x=X[i]
            if x>B:break
            visit(i+1,V+(x,),B-x)
    visit(0,(),q)
    return totals,hit
total=full=0
survivors=set()
for q in range(7,81):
    (a,b),hit=investigate(q)
    total+=a
    full+=b
    survivors.update(hit)
check((total,full)==(1919193,2113227))
table={(11,(1,2,3,4)),(11,(1,2,3,5))}
for k in range(3,13):
    for q in [2**k-1,2**k+1]:
        if q>4096 or q in (9,17):continue
        O=tuple(sorted(min(2**i,q-2**i) for i in range(k)))
        check(sum(O)==q-(1 if q%4==3 else 2))
        table.add((q,O))
check(len(table)==19 and {v for v in table if v[0]<=80}==survivors)
print("Sets through 80, strict and inclusive",total,full)
print("Passing inclusive integer test",sorted(survivors))
def sine(x,k):
    return sum((-1)**i*x**(2*i+1)/factorial(2*i+1)for i in range(k+1))
num=sine(Q(314160,1100000),2)
rough=sum(-(-10**18*num/sine(r*Q(314159,1100000),3)//1) for r in [3,4,5])
check(rough<=967162085323104723)
def arctan(n,w):return sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(w))
l=16*arctan(5,24)-4*arctan(239,25)
h=16*arctan(5,25)-4*arctan(239,24)
ub=sum(sine(h/11,16)/sine(r*l/11,17)for r in [3,4,5])
check(ub*10**18<967136742208932620)
print("At eleven, ceilings scaled by 10^18",rough,-(-10**18*ub//1))
for q,A in sorted(table):
    if q==11:continue
    for x in A:
        r=sorted(min(y*pow(x,-1,q)%q,-y*pow(x,-1,q)%q) for y in A if y!=x)
        check(tuple(r)==A[1:])
    flips=[x for x in A if q-2*x<=q-sum(A)]
    check(flips==[max(A)])
    if q%4==3:
        for toggle in [False,True]:
            V=set(A)
            if toggle:V.remove(max(A));V.add(q-max(A))
            check(all(2*x%q in V for x in V)==toggle)
check(len([a for q,a in table if sum(a)<q])==18)
print("All representative, sign and budget tests passed")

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


short_orbits()
