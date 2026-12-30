"""Check two exact covers by independent point permutations and arbitrary-length integers."""
from itertools import combinations, permutations, product
from math import comb, factorial

def check(flag):
    if not flag:
        raise ArithmeticError("failed incidence test")

def bits(a):
    while a:
        v=a&-a
        yield v.bit_length()-1
        a-=v

def partitions(A):
    if not A:
        yield ()
        return
    x=A[-1]
    for a,b in combinations(A[:-1],2):
        rem=tuple(i for i in A[:-1] if i!=a and i!=b)
        for t in partitions(rem):
            yield t+((a,b,x),)

def cover(q):
    n=3*q
    pt=tuple(range(n))
    ed=list(combinations(pt,2))
    pair={ij:1<<j for j,ij in enumerate(ed)}
    def code(trips):
        return sum(pair[tuple(sorted(p))] for T in trips for p in combinations(T,2))
    data=[code(P) for P in partitions(pt)]
    index={a:j for j,a in enumerate(data)}
    check(len(index)==len(data)==factorial(n)//(6**q*factorial(q)))
    P=code([pt[i:i+3] for i in range(0,n,3)])
    # Adjacent swaps within blocks and swaps of consecutive blocks generate the stabilizer.
    moves=[]
    for i in range(n):
        if i%3!=2: a,b,length=i,i+1,1
        elif i+1<n: a,b,length=i-2,i+1,3
        else: continue
        u=list(pt)
        u[a:a+length],u[b:b+length]=u[b:b+length],u[a:a+length]
        moves.append([pair[tuple(sorted((u[i],u[j])))] for i,j in ed])
    pool={x for x in data if (x&P).bit_count() in (2,3)}
    roots=[]
    while pool:
        r=min(pool)
        pool.remove(r)
        stack=[r]
        size=1
        while stack:
            edge_ids=list(bits(stack.pop()))
            for perm in moves:
                v=sum(perm[e] for e in edge_ids)
                if v in pool:
                    pool.remove(v)
                    stack.append(v)
                    size+=1
        roots.append((r,size))
    print("Points",n,"partitions",len(data),"orbits",len(roots),flush=True)
    for Q,size in roots:
        width=(P&Q).bit_count()
        # In the width-three case the first two columns have no excess left.
        cap=4-width
        options=[v for v in data if not (P&Q&v) and
                 1<=(P&v).bit_count()<=cap and 1<=(Q&v).bit_count()<=cap]
        size0=len(options)
        flags=[0]*len(ed)
        for j,v in enumerate(options):
            for e in bits(v):
                flags[e]|=1<<j
        # The first two columns have an explicit joint stabilizer.
        # Relabel the blocks and each of their triples, retaining those preserving Q.
        links=[]
        base=list(bits(Q))
        for order in permutations(range(q)):
            rearrange=[tuple(permutations(range(3*i,3*i+3))) for i in order]
            for blocks in product(*rearrange):
                u=sum(blocks,())
                if all(pair[tuple(sorted((u[ed[e][0]],u[ed[e][1]])))]&Q for e in base):
                    links.append([pair[tuple(sorted((u[i],u[j])))] for i,j in ed])
        # At width two P must have another double intersection. Use it as column three.
        third={v for v in options if width==3 or (P&v).bit_count()==2}
        reps=[]
        while third:
            x=min(third)
            reps.append(x)
            for g in links:
                third.discard(sum(g[e] for e in bits(x)))
        print("Third orbits",len(reps),"stabilizer",len(links),flush=True)
        compat=[]
        simple={}
        for v in options+[P,Q]:
            one=two=three=four=0
            for e in bits(v):
                y=flags[e]
                four |= three&y
                three |= two&y
                two |= one&y
                one |= y
            compat.append(one&~(three if width==2 else four))
            simple[v]=one&~two
        profile=[0]*n
        def walk(depth,singles,possible,old):
            profile[depth]+=1
            if depth==n-1:
                check(not singles)
                raise ArithmeticError("completion exists")
            if not singles or possible.bit_count()<n-1-depth:
                return
            # Each remaining column has to meet each old one on a different edge.
            need=n-1-depth
            for a in old:
                count=(a&singles).bit_count()
                if count<need:return
                if count==need:possible &= simple[a]
            if possible.bit_count()<need:return
            best=size0+1
            pending=singles
            while pending:
                bit=pending&-pending
                branch=possible&flags[bit.bit_length()-1]
                if not branch:return
                count=branch.bit_count()
                if count<best:
                    best=count
                    next_choices=branch
                pending^=bit
            for idx in bits(next_choices):
                chosen=options[idx]
                subset=possible&compat[idx]
                common=chosen&singles
                while common:
                    bit=common&-common
                    subset &= ~flags[bit.bit_length()-1]
                    common^=bit
                walk(depth+1,singles^chosen,subset,old+(chosen,))
        lookup={v:j for j,v in enumerate(options)}
        profile[2]=1
        for x in reps:
            live=compat[lookup[x]]
            for e in bits(x&(P|Q)):
                live &= ~flags[e]
            walk(3,P^Q^x,live,(P,Q,x))
        print("width",width,"orbit",size,"candidates",size0,"nodes",*profile[2:],flush=True)
    print("No completion on",n,"points.",flush=True)

if __name__=="__main__":
    cover(3)
    cover(4)
