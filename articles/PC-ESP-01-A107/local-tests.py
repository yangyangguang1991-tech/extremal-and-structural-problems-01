from collections import Counter,defaultdict
from itertools import product
from math import prod,gcd
words=['0000','1000','1100','0110','1011','0001']
alpha=[-2,2,-1,1,-1,1]
assert sum(alpha)==0 and all(sum(a*int(w[i]) for w,a in zip(words,alpha))==0 for i in range(4))

def signed(ring):
    assert len(set(ring))==len(ring)
    return {(ring[j],ring[k%len(ring)]):k-j for j in range(0,len(ring),2) for k in (j-1,j+1)}

def induced(cycles):
    graph=set().union(*cycles)
    for c in cycles:
        X,Y=map(set,zip(*c))
        assert set(product(X,Y)) & graph==set(c)
    return len(graph)

def match():
    for z in (3,6,9,12):
        bycoset=defaultdict(dict)
        for x in range(16):
            bycoset[x&~z][(x%4)^(x//4)]=(x,x^z)
        for m in bycoset.values():
            assert len(m)==4
            for x,y in m.values():
                for u,v in m.values():assert ((x^v).bit_count()==2)==(u==x)
            yield m
M=list(match())
assert len(set(e for m in M for e in m.values()))==64
for g in (1,2,3,8,16):
    mat=[]
    coeff=[]
    for k,m in enumerate(M[:g]):
        for l,w in enumerate(words):
            v=[]
            for i in range(6):
                if i<4:
                    x,y=m[i]
                    bit=int(w[i])
                    f=0
                else:
                    f=i-3
                    h=k+((k-i)%2)
                    x,y=h%16,h//16
                    bit=int(0<h<g and l==(5 if h==k else 1))
                v.extend([i,("s",f,x,bit),("m",f,y,bit),("t",f,x,bit)])
            mat.append(signed(v))
            coeff.append(alpha[l]*(-2)**k)
    count=induced(mat)
    rows=defaultdict(dict)
    for j,col in enumerate(mat):
        for e,x in col.items():rows[e][j]=x
    piv={}
    for r in rows.values():
        assert sum(coeff[j]*v for j,v in r.items())==0
        x=sum(1<<j for j in r)
        while x and x.bit_length() in piv:x^=piv[x.bit_length()]
        if x:piv[x.bit_length()]=x
    assert len(piv)==len(coeff)-1 and gcd(*coeff)==1
    print(g,len(mat),count,len(piv),sum(map(abs,coeff)))
    if g>2:continue
    sizes=[[abs(x)] for x in coeff]
    while True:
        # A bounded zero selection is an integral multiple of the primitive kernel vector.
        # Each endpoint of a group sum has a unique preimage under summing its parts.
        print("layers",sum(map(len,sizes)),prod(v+1 for a in sizes for v in a),2)
        if max(map(max,sizes))==1:break
        a=next(a for a in sizes if a[-1]>1)
        a.extend([1,a.pop()-1])
from math import prod
from itertools import product
from collections import Counter
from fractions import Fraction as F
a=[1-F(k,6*(k+5)) for k in range(8)]
assert a[7]**4<a[1]**2*prod(a[3:7])
assert F(327578,100000)**18<12**9*prod(a)**2<F(327579,100000)**18
for m in (3,4,5,6,7,8,10,12,20,40,100):
    w=[1]
    for j in range(1,m-1):w.append(-w[-1]-(w[-5] if j>=5 else 0))
    w.append(-sum(w))
    pivots={}
    ways=[]
    count=total=0
    for c in range(3):
        root=[m-1]*m
        for i in range(1,m-1):
            if i%3==c:
                for d in (0,1,5):
                    if i>=d:
                        assert root[i-d]==m-1
                        root[i-d]=i
        leaves=[j for j,r in enumerate(root) if r!=j]
        def divergence(L):
            v=[0]*m
            for j,l in zip(leaves,L):
                v[j]+=l
                v[root[j]]-=l
            return tuple(v)
        assert divergence([w[j] for j in leaves])==tuple(w)
        for j in leaves:
            count+=1
            total+=abs(w[j])
            q=(1<<j)^(1<<root[j])
            t=(q<<(m*c))^(q<<(m*((c+1)%3)))
            while t and t.bit_length() in pivots:t^=pivots[t.bit_length()]
            if t:pivots[t.bit_length()]=t
        if m<=8:
            ways.append(Counter(map(divergence,product(*(range(0,x+(1 if x>0 else -1),1 if x>0 else -1) for x in (w[j] for j in leaves))))))
    assert len(pivots)==2*m-2==count-1 and total==3+2*sum(map(abs,w[1:-1]))
    stat="-"
    if ways:
        v=sum(prod(t[i] for t in ways) for i in ways[0])
        assert v==2
        stat=f"{v}/{prod(sum(t.values()) for t in ways)}"
    print(m,count,len(pivots),total,2*total,stat)
