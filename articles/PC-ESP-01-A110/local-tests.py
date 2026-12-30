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

w=[1,-1,1,-1,1,-2,3]
vec=[]
old={}
for c in range(3):
    blocks=[]
    for i in range(1,7):
        if i%3==c:blocks.append([i,i-1]+([i-5] if i>=5 else []))
    blocks.append([7]+sorted(set(range(7))-set().union(*blocks)))
    for center,*leaves in blocks:
        for leaf in leaves:
            j=len(vec)//2
            for x,b in [(leaf,w[leaf]),(center,-w[leaf])]:
                vec.append((x,j))
                old[c,x,j]=b
                old[(c+1)%3,x,j]=-b
pick=[next(v for v in vec if old.get((1,)+v)==b and old.get((2,)+v)==-b) for b in (1,3)]
pick+=[v for v in vec if v not in pick][:2]
boxcheck(old,pick,3,2,[1,2,4,8])
cube=defaultdict(int)
for p,b in zip(product(range(2),repeat=3),[0,0,-1,1,-1,1,1,0]):
    for t in product(*[(v,2) for v in p]):
        cube[t]+=b*(-1)**t.count(2)
assert cube[2,2,1]==2
print("3 by 3 by 3",linecheck({x:y for x,y in cube.items() if y}))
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

def family():
    for t,s,e,dx,dy in [('H','','A',0,0),('P','A','A',1,0),('R','A','B',0,0),('Q','B','B',-1,0),('S','B','A',0,1),('T','B','',0,0)]:
        for h in range(2):
            port=(e if h else s)
            for l,w in enumerate(words):
                ring=[]
                for i,bit in enumerate(w):
                    tag=(t,h,i,bit)
                    ring.extend([(t,i),('S',tag),('M',tag),('T',tag)])
                a=port or ('closed',t,h)
                state=[(a,'in'),(a,'bit',bool(port and l==(1 if h else 5))),(a,'out')]
                ring.extend([(t,4),(t,h,-2),(t,h,-1),*state,(t,h,1),(t,h,2),(t,5)])
                ring.extend((t,'internal',k,l==(5 if h else 1)) for k in range(3))
                yield (t,h,l),signed(ring),dict.fromkeys(state,(dx,dy)) if h and port else {}
cycles=list(family())
induced([c for z,c,sh in cycles])
def dimensions(u,v):
    steps=[('H',0,0)]
    for j in range(v):
        steps.extend(('P',i,j) for i in range(u-1))
        steps.append(('R',u-1,j))
        steps.extend(('Q',i,j) for i in reversed(range(1,u)))
        steps.append(('S' if j<v-1 else 'T',0,j))
    label={s:i for i,s in enumerate(steps)}
    cells={}
    shift={}
    for z,c,sh in cycles:
        t,h,l=z
        for (X,Y),sign in c.items():
            a,b=sh.get(X,(0,0))
            r,s=sh.get(Y,(0,0))
            assert shift.setdefault((X,Y),(r-a,s-b))==(r-a,s-b)
            assert (a+s)**2==a*a+s*s
            for x,y in product(range(u),range(v)):
                if X==(t,0) and ((t=='R' and x!=u-1) or (t in 'HST' and x)):continue
                if Y[0] in ('S','T') and isinstance(Y[1],tuple) and len(Y[1])==4:
                    if (t=='H' and y) or (t=='T' and y!=v-1):continue
                i,j=x-a,y-s
                if not 0<=i+j<=u+v-2:continue
                pos=label.get((t,i,j))
                key=((X,x),(Y,y),(z,i+j))
                assert key not in cells
                cells[key]=0 if pos is None else sign*alpha[l]*(-2)**(2*pos+h)
    a,b,c,d=linecheck(cells)
    assert b==28*12*len(steps) and d==112*(4**len(steps)-1)
    print(u,v,a,b,c,d)
for u,v in [(1,1),(1,2),(2,2),(2,3),(3,4)]:dimensions(u,v)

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
