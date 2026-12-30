"""Independent tests of the developed partitions and small finite witnesses."""
from itertools import combinations,product
from collections import Counter
from math import comb
def need(x):
    if not x: raise ValueError("invalid incidence data")
def check(rows,m):
    n=len(rows[0])
    need(len(set(rows))==len(rows) and all(len(a)==n for a in rows))
    pairs=Counter(tuple(i for i in range(n) if a[i]==b[i]) for a,b in combinations(rows,2))
    need(max(map(len,pairs))<=m and all(pairs[x] for x in combinations(range(n),m)))
    hist=Counter()
    for x in pairs: hist[len(x)]+=pairs[x]
    mult=Counter(pairs[x] for x in combinations(range(n),m))
    print(len(rows),n,m,sorted(hist.items()),sorted(mult.items()))
    return hist,mult
def cyclic(n,sets,infty=False):
    need(sorted(v for group in sets for v in group)==list(range(-int(infty),n)))
    owner={v:i for i,g in enumerate(sets) for v in g}
    return [tuple(owner[(v-t)%n if v>=0 else -1] for t in range(n)) for v in range(-int(infty),n)]
P17=[[-1,0,1],[2,12,16],[3,5,11],[4,7,15],[6,13,8],[9,10,14]]
P41=[[0,2,-1],[3,4,5],[12,25,22],[29,16,19],[36,40,10],[32,28,17],[37,23,18],[35,8,13],[15,39,33],[7,24,30],[31,38,6],[27,20,11],[1,9,21],[34,26,14]]
P47=[[36,31,15],[4,9,25],[17,32,39],[2,34,27],[37,28,24],[3,12,16],[8,45,26],[13,23,42],[6,33,41],[10,30,22],[14,11,0],[40,43,7],[35,5,29],[38,21,44],[-1,1,46],[18,19,20]]
def design(n,g):
    h,d=check(cyclic(n,g,True),2)
    need(h[2]==comb(n+1,2))
    seeds={j:[] for j in range(1+n//2)}
    for v in g:
        for x,y in combinations(sorted(v),2):
            if x<0:seeds[0].append(y)
            elif y-x<=n//2:seeds[y-x].append(x)
            else:seeds[n+x-y].append(y)
    gap=[min((a-b)%n,(b-a)%n) for a,b in seeds.values()]
    need(set(gap)==set(range(1,1+n//2)))
    print(n,gap)
    if n==41:need(d=={1:779,2:41})
    if n==47:need(d=={1:1034,2:47})
if __name__=="__main__":
    for n,g in [(17,P17),(41,P41),(47,P47)]:design(n,g)
    check([tuple((x-t)**3%7 for t in range(7)) for x in range(7)],2)
    check(cyclic(10,[[0,1,3,5],[2,9],[4,8],[6,7]]),2)
    check([a for a in product((0,1),repeat=4) if sum(a)%2==0],2)
def prove_twenty():
    def turn(block,j):
        return tuple(14*(x//14)+(x+j)%14 for x in block)
    pairs=[(i,i+14) for i in range(14)]+[(28+i,35+i) for i in range(7)]
    starter=[(0,1,5),(14,16,27),(28,33,39),(6,8,37),(4,7,22),(3,11,41),(12,15,24),
             (9,32,34),(18,36,40),(17,21,30),(19,25,35),(13,20,31),(2,26,38),(10,23,29)]
    classes=[[turn(t,j) for t in starter] for j in range(14)]
    classes.append([turn((1,23,28),j) for j in range(14)])
    for d in (0,1):
        classes.append([turn(t,2*j+d) for t in ((10,38,21),(11,37,16)) for j in range(7)])
    Q=[turn((10,16,30,31),j) for j in range(14)]+[turn((0,7,16,23),j) for j in range(7)]
    need(all(sorted(x for T in C for x in T)==list(range(42)) for C in classes))
    counts=Counter(tuple(sorted(e)) for T in pairs+Q+sum(classes,[]) for e in combinations(T,2))
    need(counts==Counter(combinations(range(42),2)))
    L=list(range(42,59))
    G=pairs+[tuple(L)]
    blocks=Q+[T+(42+i,) for i,C in enumerate(classes) for T in C]
    need(len(blocks)==259 and all(len(set(T))==4 for T in blocks))
    cross=Counter(tuple(sorted(e)) for T in blocks for e in combinations(T,2))
    same=Counter(e for T in G for e in combinations(T,2))
    need(cross+same==Counter(combinations(range(59),2)) and not (cross & same))
    print("GDD",len(blocks),len(cross),len(same))
    columns=[]
    for x in range(59):
        part=[tuple(a for a in Q if a!=x) for Q in blocks if x in Q]
        if x in L:
            part += [tuple(59 if u<0 else 42+(u+x-42)%17 for u in T) for T in P17]
        else:
            part += [next(pair for pair in pairs if x in pair)+(59,)]
        need(len(part)==20 and sorted(a for T in part for a in T)==list(range(60)))
        columns.append({a:i for i,T in enumerate(part) for a in T})
    h,d=check([tuple(v[x] for v in columns) for x in range(60)],2)
    need(h[2]==1770 and sum(d.values())==1711)
if __name__=="__main__":
    prove_twenty()
