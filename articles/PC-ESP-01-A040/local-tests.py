"""Second verifier for the dyadic Pauli certificates. Use Python 3.10 or later."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations, accumulate
from math import prod
from pathlib import Path
from collections import Counter

if not __debug__:
    raise RuntimeError('Enable assertions.')

# Internal order is the four basis masks followed by their complements.
masks=(1,2,4,8,14,13,11,7)
parities=[tuple((a&m).bit_count()%2 for m in masks) for a in range(16)]
indices=range(4)
@lru_cache(None)
def transitions(active, forced):
    return Counter(tuple(bits[i] if active>>i&1 else 0 for i in range(8))
                   for bits in parities
                   if all(not(forced>>i&1) or not bits[i] for i in range(8)))

@lru_cache(160000)
def volume(size,bounds):
    # A full interval has no constraint. Independent surviving forms factor.
    if size==1:
        return 1
    active=sum(1<<i for i,b in enumerate(bounds) if b<size)
    half=size//2
    forced=sum(1<<i for i,b in enumerate(bounds) if b<=half)
    if active.bit_count()<=4 and len(transitions(active,0))==1<<active.bit_count():
        return prod(bounds)//size**4
    total=0
    for bits,ways in transitions(active,forced).items():
        child=tuple(b-half if high else min(half,b) for b,high in zip(bounds,bits))
        total+=ways*volume(half,child)
    return total

def direct_test():
    for b in product(range(1,5),repeat=4):
        for t in [(2,3,4,1),(3,4,2,4),(4,4,4,4)]:
            expected=sum(all((a^c^d^e^x)<r for x,r in zip((a,c,d,e),t))
                         for a,c,d,e in product(*map(range,b)))
            assert expected==volume(4,b+t)

@lru_cache(None)
def moments(x):
    assert P<=x<=2*P
    def E(k):
        return Q(x,2*P)*(1+Q(2*P-x,x)**(k-1))
    f=(1+E(6))/2 if mode==182 else max(Q(37,45),(2+E(4)+2*E(6))/5)
    return x**3*f,f/x

def gamma(x):
    return moments(x)[0]

def lam(x):
    return moments(x)[1]

def complement(i,j,z,l):
    assert 0<i<j<4
    return gamma(z)**2*lam(l[i])*lam(l[j])/l[6-i-j]**4

def six(i,j,z,l):
    # Group the four basis entries and the two chosen complementary entries.
    left,right=sorted(set(indices)-{i,j})
    pairs=((l[i],z),(l[j],z),(l[left],l[right]))
    def mass(v):
        return P**3+prod(w-P for w in v)
    least=min(mass((a,c,e))*mass((b,d,f))
              for (a,b),(c,d),(e,f) in product(*[(t,t[::-1]) for t in pairs]))
    return Q(z*z*least,P**4*prod(l))

def change(v,i,z):
    return v[:i]+(z,)+v[i+1:]

def verify(line,base):
    words=iter(line.split())
    todo=[(base,tuple(2*x for x in base),0)]
    while todo:
        lo,up,depth=todo.pop()
        l=tuple(accumulate(lo,max))
        u=tuple(accumulate(up[::-1],min))[::-1]
        assert all(x<=y for x,y in zip(l,u))
        token=next(words)
        counts['depth']=max(counts['depth'],depth)
        if token in ('0','1','2','3'):
            counts['branches']+=1
            i=int(token)
            mid=(l[i]+u[i])//2
            assert l[i]<mid<u[i]
            todo.append((change(l,i,mid),u,depth+1))
            todo.append((l,change(u,i,mid),depth+1))
            continue
        def N(s):
            return volume(2*P,(u if mode==185 else l)+s)
        v=(l[3],l[3],l[3],l[2])
        n=N(v)
        b=prod(u)
        if token=='R':
            counts['direct']+=1
            assert C*n>=b
            continue
        assert l[0]>=P
        counts['mixed']+=1
        if l[0]==P:
            counts['clamped']+=1
        p,sep,tail=token.partition('X')
        if mode==185:
            steps=p.split('/')
        else:
            assert p.startswith('P')
            steps=['P'+s for s in p[1:].split('/')]
        counts['maxsteps']=max(counts['maxsteps'],len(steps))
        for step in steps:
            kind=step[0]
            z=tuple(map(int,step[1:].split(',')))
            threshold=C*n/b
            counts[kind]+=1
            if kind=='P':
                assert len(z)==4 and any(z)
                for i,t in enumerate(z):
                    if t:
                        assert v[i]<t<=2*P and (l[0]>P or i==0)
                        bound=gamma(t)*prod(lam(l[k]) for k in indices if k!=i)
                        assert bound<=threshold**4
                        counts['raised']+=1
                v=tuple(t or x for t,x in zip(z,v))
                n=max(n,N(v))
            elif kind=='C' and mode==185:
                bits,t=z
                S=[i for i in indices if bits>>i&1]
                assert 0<bits<16 and len(S)>=2 and P<=t<=2*P
                for i,j in combinations(S,2):
                    if six(i,j,t,l)<=threshold**2:
                        counts['six']+=1
                    else:
                        assert i and complement(i,j,t,l)<=threshold**4
                        counts['second plane']+=1
                n=max(n,min(N(tuple(max(t,r) if j in S and j!=i else r
                                    for j,r in enumerate(v))) for i in S))
            elif kind=='H' and mode==185:
                assert len(z)==4 and 17*l[0]>=20*P and 10*u[3]<=17*P
                assert all(x<y and 10*y<=17*P for x,y in zip(v,z))
                d=max(Q(y-x,x) for x,y in zip(v,z))
                assert Q(9,16)*(1+d/4)**4*prod(v)<=threshold**2*prod(l)
                n=max(n,min(N(change(v,i,z[i])) for i in indices))
            else:
                raise ValueError(step)
        if sep:
            assert mode==183
            i,j,t=map(int,tail.split(','))
            assert v[i]<t<=2*P and v[j]<t
            assert complement(i,j,t,l)<=(C*n/b)**4
            n=min(N(change(v,k,t)) for k in (i,j))
            counts['joint']+=1
        assert C*n>=b
    assert next(words,None) is None

if __name__=='__main__':
    source,=Path(__file__).with_name('code').glob('*-tree.txt')
    mode=int(source.name.split('-')[0])
    P,C={182:(512,Q(63,32)),183:(1024,Q(191,100)),
         185:(1024,Q(1839999985515407,10**15))}[mode]
    direct_test()
    counts=Counter()
    ucount=3 if mode==182 else 4
    assert C*Q(13,20)*Q(2**(ucount-1),2**(ucount-1)+1)>1
    assert C*Q(13,20)*Q(2**ucount,2**ucount+1)**2>1
    boxes=[(v,v,u,P) for a in range(ucount) for u in [P>>a]
           for j in range(ucount+1) for v in [u>>j]]
    rows=source.read_text('ascii').splitlines()
    assert len(boxes)==len(rows)
    for row,box in zip(rows,boxes):
        verify(row,box)
    assert counts['direct']+counts['mixed']==counts['branches']+len(rows)
    print('Coefficient',C,'roots',len(rows))
    for k,v in sorted(counts.items()):
        print(k,v)
    print('Every required terminal comparison passed.')
