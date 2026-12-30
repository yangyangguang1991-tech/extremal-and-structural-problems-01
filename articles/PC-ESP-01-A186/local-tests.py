"""Six-row classification with the heaviest columns first and an independent clique search."""
from itertools import product, permutations, combinations
from collections import Counter
from math import isqrt

def check(x):
    if not x:raise ValueError("incidence check")
words={s[i:]+s[:i] for s in ('00010223121','00303110132','33302212321') for i in range(11)}
match=Counter(tuple(i for i in range(11) if x[i]==y[i]) for x,y in combinations(words,2))
hist=Counter()
for a,c in match.items(): hist[len(a)]+=c
trip=Counter(match[t] for t in combinations(range(11),3))
check(len(words)==33 and hist=={0:11,1:44,2:143,3:330} and trip=={1:77,2:33,3:33,4:22})
print("Positive array",sorted(hist.items()),sorted(trip.items()))
bounds=[(i+isqrt((4*i-3)*i*i))//4+(16-i)*((i-1)//2)+(16-i)**2//3 for i in range(7,17)]
check(max(bounds)<75)
print("Edges",*bounds)
pairs=list(combinations(range(6),2))
def encode(v):return sum(1<<a for a,(j,k) in enumerate(pairs) if v[j]==v[k])
columns={encode(v):v for v in product(range(3),repeat=6) if encode(v).bit_count()<=6}
order=sorted(columns,key=lambda x:(-x.bit_count(),x))
part={x:i for i,x in enumerate(order)}
maps=set()
for perm in permutations(range(6)):
    maps.add(tuple(part[encode(tuple(columns[x][j] for j in perm))] for x in order))
check(len(maps)==720)
def canonical(a):
    # Full-orbit criterion at the boundary of heavy and light columns.
    return min(tuple(sorted(g[j] for j in a)) for g in maps)
heavy=[j for j,a in enumerate(order) if a.bit_count()>3]
light=[j for j,a in enumerate(order) if a.bit_count()==3]
check(len(light)==15)
def dominating(v):
    for i in range(6):
        if sum(1 for k,p in enumerate(pairs) if i in p for j in v if order[j]>>k&1)>len(v)+1:
            return True
    return False
prefixes={()}
for _ in range(3):
    prefixes |= {canonical(a+(j,)) for a in prefixes for j in heavy
                 if sum(order[x].bit_count()-3 for x in a+(j,))<=3}
reps=set()
def close(a,start,one,two):
    if len(a)==9:
        reps.add(canonical(a))
        return
    for i in range(start,len(light)):
        k=light[i]
        v=order[k]
        if not v&two:
            close(a+(k,),i,one|v,two|(one&v))
for a in sorted(prefixes):
    if dominating(a):continue
    one=two=0
    for i in a:
        v=order[i]
        if two&v:break
        two|=one&v
        one|=v
    else:
        close(a,0,one,two)
if len(reps)!=14:raise ArithmeticError(len(reps))
print("Heavy prefixes",len(prefixes),"orbits",len(reps),flush=True)
def code(v):return sum(1<<(3*i+x) for i,x in enumerate(v))
universe=[code(v) for v in product(range(3),repeat=9)]
def extend(C):
    B=[code(v) for v in zip(*(columns[order[j]] for j in C))]
    A=[u for u in universe if all((u&v).bit_count()<=3 for v in B)]
    f=[sum(1<<i for i,y in enumerate(A) if (x&y).bit_count()<=2) for x in A]
    g=[sum(1<<i for i,y in enumerate(A) if (x&y).bit_count()<=3) for x in A]
    def full(K,d):
        while K.bit_count()>=d:
            x=K&-K
            K-=x
            if d==1 or full(K&f[x.bit_length()-1],d-1):return True
        return False
    def first(K,J,left,targets):
        if J.bit_count()<targets:return False
        if not left:return full(J,targets)
        while K.bit_count()>=left:
            x=K&-K
            K-=x
            i=x.bit_length()-1
            if first(K&f[i],J&g[i],left-1,targets):return True
        return False
    allbits=(1<<len(A))-1
    for u in (5,6):
        check(not first(allbits,allbits,u,10-u))
    return len(A)
print("Suffixes",sorted(extend(C) for C in sorted(reps)))
print("Neither class pattern extends.")
