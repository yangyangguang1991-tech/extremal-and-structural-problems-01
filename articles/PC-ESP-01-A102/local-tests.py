"""Generate the flag incidence columns and reduce binary pivots independently."""
from collections import defaultdict
from itertools import permutations
def run(R,S,want):
    A,B=0,1
    labels=[(A,A,1,0),(B,B,-1,0),(A,B,0,0),(B,A,0,1)]
    rows=defaultdict(int)
    basis={}
    cols=degree=nonzero=0
    def emit(p,cycles,shift):
        nonlocal cols,degree,nonzero
        # Sign and order in an oriented triangle.
        for idx,(tri,sign,last) in enumerate(cycles):
            for h,k,l in permutations(range(3)):
                x=tri[h]; e=tuple(sorted([x,tri[k]]))
                z=(p,idx)
                dx=shift[0] if last and x[0] in [0,1] else 0
                dy=shift[1] if last and all(w[0] in [0,1] for w in e) else 0
                for i in range(R):
                    if x in [(6,0),(8,0),(10,0),(11,0)]:
                        limit=R-1 if x==(6,0) else 0
                        if i!=limit:continue
                    for j in range(S):
                        if p in [4,5] and (p+6,0) in e and (p-4,0) in e and j!=(S-1 if p==5 else 0):continue
                        a,b=i-dx,j-dy
                        t=a+b
                        if not 0<=t<=R+S-2:continue
                        keys=[(0,x,i,e,j),(1,x,i,z,t),(2,e,j,z,t)]
                        col=0
                        for key in keys:
                            if key not in index:index[key]=len(index)
                            col|=1<<index[key]
                        cols+=1
                        while col:
                            j0=col.bit_length()
                            if j0 not in basis:
                                basis[j0]=col
                                break
                            col^=basis[j0]
                        if p==4:
                            factor=int((a,b)==(0,0))
                        elif p==5:
                            factor=-(1<<(2*R*S-1)) if (a,b)==(0,S-1) else 0
                        elif 0<=a<R and 0<=b<S and 0<=a+shift[0]<R and 0<=b+shift[1]<S and (p!=2 or a==R-1) and (p!=3 or a==0):
                            step=2*R*b+(a if p in [0,2] else 2*R-1-a)
                            factor=1<<step
                        else:factor=0
                        if factor:
                            nonzero+=1
                            co=sign*factor*(1 if k==(h+1)%3 else -1)
                            degree+=max(co,0)
                            for key in keys:rows[key]+=co
    def C(x,i):
        return (x,i%(3 if x<2 else 6))
    index={}
    for p,(u,z,dx,dy) in enumerate(labels):
        w,v=2*p+2,2*p+3
        T=[]
        for i in range(3):
            # Fan from the initial vertex over the chain of four vertices.
            q=[C(w,2*i+j) for j in range(3)]+[C(u,i+1)]
            T.extend([((C(u,i),x,y),1,False) for x,y in zip(q,q[1:])])
        for f,g in [(w,v),(v,z)]:
            for j in range(6):
                a,b,c,d=C(f,j),C(f,j+1),C(g,j+1),C(g,j)
                T.extend([((a,b,c),-1,g==z),((a,c,d),-1,g==z)])
        emit(p,T,(dx,dy))
    for u in (A,B):
        emit(4+u,[(((10+u,0),C(u,j),C(u,j+1)),1,False) for j in range(3)],(0,0))
    assert not any(rows.values())
    assert (cols,nonzero)==want,(cols,nonzero,want)
    assert len(basis)==cols-1 and degree==108*2**(2*R*S-1)-90
    print(R,S,cols,nonzero,len(basis),degree)
for r,s,c,h in [(1,1,744,234),(2,2,3144,1422),(3,3,7120,3402),(4,4,12672,6174),(1,5,4024,1818),(5,1,3912,1818),(2,3,4752,2214),(3,2,4724,2214),(3,5,11912,5778),(5,3,11856,5778)]:
    run(r,s,(c,h))
