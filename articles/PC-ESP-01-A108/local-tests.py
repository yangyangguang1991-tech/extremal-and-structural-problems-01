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
