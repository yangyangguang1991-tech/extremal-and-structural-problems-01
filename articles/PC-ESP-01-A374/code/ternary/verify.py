from itertools import permutations,product
from collections import Counter
import json,math,hashlib,csv
from pathlib import Path
P=Path(__file__).parent
perms=[tuple(3*a[j]+b[i]if t else 3*a[i]+b[j]for i in range(3)for j in range(3)) for a,b in product(permutations(range(3)),repeat=2)for t in [0,1]]
def key(z,r):
    g=math.gcd(*z,*[x for f in r for a in f for x in a]);assert g>0
    best=None
    for p in perms:
        a=[z[i]//g for i in p]+[len(r)]
        blocks=sorted(tuple([len(f)]+[v for row in sorted(tuple(x[i]//g for i in p)for x in f)for v in row])for f in r)
        a+=list(v for f in blocks for v in f);a=tuple(a)
        if best is None or a<best:best=a
    return best
def decode(x):
    z=x[:9];m=x[9];p=10;r=[]
    for y in range(m):
        n=x[p];p+=1;f=[]
        for b in range(n):f.append(x[p:p+9]);p+=9
        r.append(f)
    assert p==len(x)
    return z,r
def exactrank(A,n):
    # Exact integer row elimination with primitive gcd reduction (any field characteristic zero).
    piv=[None]*n;k=0
    for a in A:
        a=list(a)
        for j in range(n):
            x=a[j]
            if not x:continue
            if piv[j] is None:
                g=math.gcd(*a);a=[v//g for v in a]
                piv[j]=a;k+=1;break
            q=piv[j][j];a=[q*u-x*v for u,v in zip(a,piv[j])];g=math.gcd(*a)
            if g:a=[u//g for u in a]
    return k
def modrank(A,n,p):
    piv=[None]*n;k=0
    for row in A:
        a=[x%p for x in row]
        for j in range(n):
            if not a[j]:continue
            if piv[j]is None:
                a=[x*pow(a[j],-1,p)%p for x in a];piv[j]=a;k+=1;break
            q=a[j];a=[(x-q*y)%p for x,y in zip(a,piv[j])]
    return k
def affine(t):
    C=[t[0],t[3]-t[0],t[6]-t[0],t[1]-t[0],t[2]-t[0]]
    assert all(sum(x*y for x,y in zip(C,[1,int(a==1),int(a==2),int(j==1),int(j==2)]))==t[3*a+j] for a,j in product(range(3),repeat=2))
    return C
def feat(a,j,bs,arity):
    A=[1,int(a==1),int(a==2),int(j==1),int(j==2)]
    return A+[x*int(bs[y]==b)for y,n in enumerate(arity)for b in range(1,n)for x in A]
def slackkey(x):
    P=x['P'];p=x['p'];h=[[max(a[i]for a in f)for i in range(9)]for f in P]
    z=[p[i]-sum(t[i]for t in h)for i in range(9)]
    r=[[[h[j][i]-a[i]for i in range(9)]for a in f]for j,f in enumerate(P)]
    return key(z,r)
def aut(z,r):
    base=Counter(tuple(sorted(map(tuple,f)))for f in r);factor=math.prod(math.factorial(x)for x in base.values())
    out=0
    for p in perms:
        if tuple(z[i]for i in p)!=tuple(z):continue
        x=Counter(tuple(sorted(tuple(a[i]for i in p)for a in f))for f in r)
        if x==base:out+=factor
    return out
def surj(n,k):return sum((-1)**i*math.comb(k,i)*(k-i)**n for i in range(k+1))
def lifts(A,target):
    n=len(target);m=len(A['arity'])
    if m>n:return 0
    s=sum(math.prod(surj(target[j],k) if target[j]>=k else 0 for j,k in zip(p,A['arity'])) for p in permutations(range(n),m))
    assert (72*s)%A['aut']==0
    return 72*s//A['aut']
T=json.load(open(P/'titov-atlas.json'));orig={key(x['z'],x['r']):i+1 for i,x in enumerate(T)}
C=json.load(open(P/'catalogue.json'));K=[slackkey(x)for x in C]
assert len(K)==len(set(K))==len(orig)==114
assert set(K)==set(orig)
print('PASS exact primitive coefficient-set equality with Titov independent public atlas, all 114')
records=[];count=Counter();profiles=Counter();words=ties=0
for q,x in zip(C,K):
    z,r=decode(x);arity=tuple(map(len,r));m=len(r)
    assert min(z)==0 and min(min(a)for f in r for a in f)>=0
    assert all(min(a[i]for a in f)==0 for i in range(9)for f in r)
    assert all(len(set(f))==len(f)for f in r)
    base=affine([z[q]+sum(f[0][q]for f in r)for q in range(9)])
    cc=base[:]
    for f in r:
        for b in f[1:]:cc+=affine([x-y for x,y in zip(b,f[0])])
    n=5*(1+sum(b-1 for b in arity));assert len(cc)==n and any(cc)
    V=[]
    for a,j in product(range(3),repeat=2):
        q0=3*a+j
        for bs in product(*(range(t)for t in arity)):
            u=z[q0]+sum(f[b][q0]for f,b in zip(r,bs))
            assert u>=0;words+=1
            w=feat(a,j,bs,arity);assert sum(a*b for a,b in zip(w,cc))==u
            if not u:V.append(w);ties+=1
    assert exactrank(V,n)==modrank(V,n,1009)==modrank(V,n,1013)==n-1
    count[(m,sum(v>0 for v in z))]+=1;profiles[arity]+=1
    records.append(dict(id=q['id'],z=z,r=r,arity=arity,coefficients=cc,dimension=n-1,tight=len(V),titov_index=orig[x],aut=aut(z,r)))
assert count=={(2,0):2,(3,0):29,(4,0):54,(4,1):1,(5,0):28}
print('PASS full deterministic validity and exact integer rank + two prime checks',words,ties,dict(count))
for target in [(3,3,3),(5,5)]:
    a=[lifts(x,target)for x in records];p=6*sum(target)
    print('published subscenario',target,'nontrivial reduced cores',sum(x>0 for x in a),'nontrivial labelled',sum(a),'positivity labelled',p,'total',sum(a)+p,'reduced cores including positivity',sum(x>0 for x in a)+1)
# binary profile subset and per reduced Alice copy check
binary=[x for x in records if set(x['arity'])=={2}]
assert len(binary)==9
print('binary',len(binary),'genuine multiout',len(records)-len(binary))
json.dump(records,open(P/'facets.json','w'),separators=(',',':'))
with open(P/'facets.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['ID','Bob arities','Dimension','Tight vertices','Titov atlas index','Stabilizer order','Integer coefficients in documented block order'])
    for r in records:w.writerow([r['id'],'/'.join(map(str,r['arity'])),r['dimension'],r['tight'],r['titov_index'],r['aut'],' '.join(map(str,r['coefficients']))])
print('Titov atlas SHA256',hashlib.sha256((P/'titov-atlas.json').read_bytes()).hexdigest())
def compositions(n,k):
    if k==1:
        if n>=1:yield(n,)
        return
    for i in range(1,n-k+2):
        for s in compositions(n-i,k-1):yield(i,)+s
def decorated_keys(A,target):
    z,r=A['z'],A['r'];m=len(r);keys=set()
    if m>len(target):return keys
    patterns=set()
    for inj in permutations(range(len(target)),m):
        pattern=(tuple(target[j] for j in inj),tuple(sorted(target[j] for j in range(len(target)) if j not in inj)))
        if pattern in patterns:continue
        patterns.add(pattern)
        opts=[list(compositions(target[j],len(f)))for j,f in zip(inj,r)]
        for mult in product(*opts):
            unused=tuple(sorted(target[j]for j in range(len(target))if j not in inj))
            best=None
            for p in perms:
                blocks=tuple(sorted(tuple(sorted((k,tuple(a[i]for i in p))for k,a in zip(mc,f)))for mc,f in zip(mult,r)))
                val=(tuple(z[i]for i in p),unused,blocks)
                if best is None or val<best:best=val
            keys.add(best)
    return keys
for target in [(3,3,3),(5,5),(3,3,3,3,3)]:
    ks=[decorated_keys(r,target)for r in records]
    # Distinct reduced cores disjoint, as deleting copies and inactive settings recovers the core.
    num=sum(map(len,ks));lab=sum(lifts(r,target)for r in records)+6*sum(target)
    print('physical outcome lifts, target',target,'classes',num+1,'labelled',lab)
    assert (num+1,lab)=={(3,3,3):(38,793854),(5,5):(15,286260),(3,3,3,3,3):(290,1283024970)}[target]
def copycheck(r):
    allv=[r['z']]+[a for f in r['r']for a in f]
    rows=[tuple(a[3*i+j]for a in allv for j in range(3))for i in range(3)]
    cols=[tuple(a[3*i+j]for a in allv for i in range(3))for j in range(3)]
    return len(set(rows)),len(set(cols))
cc=Counter(tuple(sorted(copycheck(r))) for r in records)
print('Alice distinct effective label counts',dict(cc))
print('Alice duplicate-lift IDs',[(r['id'],r['arity'],copycheck(r))for r in records if copycheck(r)!=(3,3)])
print('known subscenario union cores',sum(lifts(r,(3,3,3))>0 or lifts(r,(5,5))>0 for r in records),'multiout',sum((lifts(r,(3,3,3))>0 or lifts(r,(5,5))>0)and max(r['arity'])>2 for r in records))
# Literal published ZG Table 2 rows (2 through 10, excluding positivity).
# Each function gives g and list of ell values on the response grid.
def zg(c,i,j):
    r0,r1,r2=[int(i==a)for a in range(3)];c0,c1,c2=[int(j==a)for a in range(3)]
    r=r1+r2;co=c1+c2
    return {
        2:(c0,[1-r0-c0,r0-c0]),
        3:(2*c0,[r0-c0,r1-c0,r2-c0]),
        4:(2*r1+r2,[1-r2-c0,r0-r1+c1-c2,r0-r1-c1+c2]),
        5:(c0,[1-r0-c0,1-r1-c0,1-r2-c0]),
        6:(2*c0+c1,[-r0+c2,1-r1-c1,r0-r2-c0+c2,r2-c0]),
        7:(1-r0,[1-r1-c0,1-r2-c0,r0-c1,r0-c2]),
        8:(1,[-r0+c0,-r1+c1,r0-c1,r1-c0]),
        9:(1-r0,[1-r1-c0,1-r1-c1,1-r2-c0,1-r2-c1,r0-c2]),
        10:(1+r-co,[-r1+c1,-r1+c2,-r2+c1,-r2+c2,r+co-1])
    }[c]
keys={key(r['z'],r['r']):r for r in records}
zgids=[]
for c in range(2,11):
    v=[zg(c,i,j)for i,j in product(range(3),repeat=2)];g=[x[0]for x in v];ell=list(zip(*(x[1]for x in v)))
    z=[g[i]+sum(min(0,l[i])for l in ell)for i in range(9)]
    r=[[[max(0,-x)for x in l],[max(0,x)for x in l]]for l in ell]
    q=keys[key(z,r)]
    zgids.append((c,q['id'],q['titov_index']))
assert len(set(x[1]for x in zgids))==9
assert {x[1]for x in zgids}=={r['id']for r in binary}
print('PASS all nine literal ZG Table 2 coefficient matches',zgids)
json.dump({'zg':zgids,'alice_effective':dict((str(k),v)for k,v in cc.items())},open(P/'crosswalk.json','w'),indent=2)
