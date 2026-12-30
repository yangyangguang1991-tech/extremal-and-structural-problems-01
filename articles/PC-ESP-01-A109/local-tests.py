from itertools import product
from collections import defaultdict
from math import gcd
def linecheck(cells,prime=5):
    # Work with line equations on cell variables, shortest equations first.
    rows=defaultdict(list)
    for j,cell in enumerate(cells):
        for axis in range(len(cell)):
            rows[axis,cell[:axis]+cell[axis+1:]].append(j)
    val=list(cells.values())
    assert any(val) and gcd(*val)==1
    piv={}
    for a in sorted(rows.values(),key=len):
        assert sum(val[j] for j in a)==0
        eq=dict.fromkeys(a,1)
        while eq:
            j=min(eq)
            if j not in piv:
                v=pow(eq[j],-1,prime)
                piv[j]={k:x*v%prime for k,x in eq.items()}
                break
            v=eq[j]
            for k,x in piv[j].items():
                t=(eq.get(k,0)-x*v)%prime
                if t:eq[k]=t
                elif k in eq:del eq[k]
    assert len(piv)==len(cells)-1,(len(piv),len(cells))
    return len(cells),sum(x!=0 for x in val),len(piv),sum(max(x,0) for x in val)

def boxcheck(old,anchors,gamma,p,tests):
    print("base",linecheck(old))
    def faces(cell):
        return {(i,cell[:i]+cell[i+1:]) for i in range(len(cell))}
    for T in tests:
        layers={}
        for k in range(T):
            for bits in product((0,1),repeat=p):
                cells={}
                for point,w in old.items():
                    last=point[-p:]
                    if last not in anchors:
                        cells[point]=w
                        continue
                    a=anchors.index(last)
                    if a<2:
                        j=k+a
                        fresh=tuple(('end',j%2,j if b and 0<j<T else 0) for b in bits)
                    else:
                        omit=a-2
                        fresh=(('tag',omit,k,bits[:omit]+bits[omit+1:]),)*p
                    for tup in product(*zip(last,fresh)):
                        diff=sum(x!=y for x,y in zip(tup,last))
                        if diff:cells[point[:-p]+tup]=w*(-1)**(diff-1)
                scale=(-gamma)**k*(-1)**sum(bits)
                layers[k,bits]={x:scale*y for x,y in cells.items()}
        union=set().union(*layers.values())
        proj={x:faces(x) for x in union}
        for layer in layers.values():
            pairs=set().union(*(proj[x] for x in layer))
            assert {x for x,f in proj.items() if f<=pairs}==set(layer)
        r=linecheck({x+(s,):w for s,layer in layers.items() for x,w in layer.items()})
        print("T",T,"union",len(union),"cells/support/rank/degree",r)
def triangles(t,compressed):
    n=t*(t-1)
    def tri(a,b,h):
        return tuple(sorted([((a+i)%9,(b+j)%9) for i,j in product(range(2),repeat=2) if i+j!=2-2*h],key=lambda x:(x[0]+2*x[1])%3))
    out=set(tri(0,0,1)+tri(4,0,1))
    inp=set(tri(0,4,0))
    cells={}
    for k in range(n):
        for a,b,h in product(range(9),range(9),range(2)):
            face=tri(a,b,h)
            def name(r,v):
                if v in inp and k>0:key,l='shared',k
                elif v in out and k<n-1:key,l='shared',k+1
                else:key,l=v,k
                return key,l%(t-1+r) if compressed else l
            cell=tuple(name(i,v) for i,v in enumerate(face))
            if all(key=='shared' for key,l in cell):continue
            assert cell not in cells
            cells[cell]=(-1)**h * 2**k
    assert len(cells)==159*n+3
    return cells

A=triangles(2,False)
positions=list(A)
choices=[next(x for x,v in A.items() if v==i) for i in (1,2)]+[positions[j] for j in (3,5,9)]
boxcheck(A,choices,2,3,(1,2,4,7))

for t in [2,4,6,8,10,14]:
    C=triangles(t,True)
    print(t,t*(t-1),*(len(set(s)) for s in zip(*C)),linecheck(C),max(map(abs,C.values())))
