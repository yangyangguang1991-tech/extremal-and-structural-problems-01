from itertools import combinations_with_replacement,product
def poly(roots,m=16):
    a=[1]
    for t in roots:
        a=[(b-t*c)%m for b,c in zip([0]+a,a+[0])]
    return tuple(a)
def sub(f,g,m=16):
    return tuple((a-b)%m for a,b in zip(poly(f),poly(g)))
cases={}
for f in combinations_with_replacement(range(0,8,2),4):
    for g in combinations_with_replacement(range(1,8,2),4):
        w=sub(f,g,8)
        if w[0]%4!=1 or w[1]%4!=2 or w[2]%4 or w[3]: continue
        def pair(x):
            return next((i for i in range(1,4) if (x[i]-x[0])%4),0)
        i,j=pair(f),pair(g)
        assert i*j
        a,b=list(f),list(g)
        def variants(r,t):
            for d,e in product((0,1), repeat=2):
                z=r[:]
                z[0]+=8*d+4*e
                z[t]-=4*e
                yield z
        images={sub(x,y) for x in variants(a,i) for y in variants(b,j)}
        assert len(images)==16 and {tuple(c%8 for c in k) for k in images}=={w}
        cases[w]=cases.get(w,0)+1
assert len(cases)==8
print('quartic targets and their multiset counts',sorted(cases.items()))
def k(n):
    if n<=1: return 0
    t=n-1
    j=t.bit_length()-1
    return t-t.bit_count()+j-int(j>=2 and n<=5*(1<<(j-2)))
for n in range(3,1501):
    cost=min(max(a+k(a),n-a+k(n-a)) for a in range(1,n))
    assert cost-int(n==5)==k(n)
print('all binary splits through 1500', [k(n) for n in range(8,17)])