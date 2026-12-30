"""Additional exact checks. Run this file inside its article code directory."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter, deque
from pathlib import Path
import json,re
here=Path(__file__).resolve().parent
if not __debug__:raise ValueError('Enable assertions')

def wiener(script):
    # Read the data literal only. The JavaScript program is never executed.
    records=json.loads(script.split('const changes=',1)[1].split('function assert',1)[0])
    points=[v for v in product(range(3),repeat=4) if next((t for t in v if t),0)==1]
    lookup={v:i for i,v in enumerate(points)}
    def norm(v):
        k=next(c for c in v if c)
        return tuple(k*c%3 for c in v)
    lines=set()
    for i,j in combinations(range(40),2):
        a,b,c,d=points[i]
        e,f,g,h=points[j]
        if (a*f-b*e+c*h-d*g)%3:continue
        L={i,j}
        for t in (1,2):L.add(lookup[norm(tuple((x+y*t)%3 for x,y in zip(points[i],points[j])))])
        assert len(L)==4
        lines.add(tuple(sorted(L)))
    assert len(lines)==40
    G={80:{(x,y) for y,l in enumerate(sorted(lines),40) for x in l}}
    def verify(n,hist):
        vs=sorted({x for a,b in G[n] for x in (a,b)})
        assert len(vs)==n and len(G[n])==2*n
        index={v:i for i,v in enumerate(vs)}
        rows=[1<<i for i in range(n)]
        for a,b in G[n]:
            assert a<b
            i,j=index[a],index[b]
            rows[i]|=1<<j
            rows[j]|=1<<i
        assert all(x.bit_count()==5 for x in rows)
        reach=[1<<i for i in range(n)]
        found=[]
        while sum(s.bit_count() for s in reach)<n*n:
            step=reach.copy()
            for i,mask in enumerate(rows):
                while mask:
                    j=(mask&-mask).bit_length()-1
                    step[i]|=reach[j]
                    mask&=mask-1
            delta=sum((a^b).bit_count() for a,b in zip(step,reach))
            assert delta>0 and delta%2==0
            found.append(delta//2)
            reach=step
        assert hist==found
        value=sum(t*m for t,m in enumerate(found,1))
        gap=value-n*(4*n-76)//2
        if n in (72,89):assert gap=={72:39,89:46}[n]
        else:assert gap<min(41,34+max(0,n-81))
        print(n,value,gap)
    verify(80,[160,480,1440,1080])
    for n,parent,vertices,minus,plus,hist in records:
        assert n not in G
        edges={e for e in G[parent] if not set(vertices).intersection(e)}
        for e in minus:edges.remove(tuple(sorted(e)))
        for e in plus:
            x=tuple(sorted(e))
            assert x not in edges
            edges.add(x)
        G[n]=edges
        verify(n,hist)
    assert set(G)==set(range(72,90))

wiener((here/'04.cjs').read_text(encoding='utf-8-sig'))
