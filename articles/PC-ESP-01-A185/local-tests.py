"""Ternary rank and cut calculation, using submatrix kernels, with no external files.
Nine-site inputs from Danielsen, arXiv:0801.3773, page 14, setting the
diagonal to zero. The four fixed witnesses are those tested in A185.
"""
from itertools import product,combinations,permutations
from collections import Counter
from math import comb
graphs=[["022100022","201000121","210002211","100021001","000202111","002120110","012011002","221011002","211110220"],["022222221","200000212","200020102","200010120","202101221","200010011","221120021","210221201","122011110"],["020002121","200212010","000012011","020001011","011001221","222110121","100021011","211122101","101111110"],["002022022","002200201","220001020","020000121","200000211","201000112","020121010","202211101","210112010"]]
witnesses=[(35,88,"220210000 010201000 120000100"),(11,84,"012100000 120010000 010000100"),(14,97,"121100000 111001000 210000100"),(14,81,"101100000 212010000 110000100")]
def require(ok):
    if not ok:raise ArithmeticError("Failed ternary test")
def null(rows,n):
    # Pivot from the right on columns, keeping only echelon rows.
    R={}
    for row in rows:
        x=[c%3 for c in row]
        for j in reversed(range(n)):
            c=x[j]
            if c==0:continue
            if j not in R:
                R[j]=[c*t%3 for t in x]
                break
            t=R[j]
            for k in range(j+1):x[k]=(x[k]-c*t[k])%3
    out=[]
    for f in range(n):
        if f in R:continue
        x=[int(i==f) for i in range(n)]
        for j in sorted(R):x[j]=-sum(a*b for a,b in zip(R[j],x))%3
        out.append(x)
    return out

def inspect(G,index=None):
    n=len(G)
    N=range(n)
    h=n//2
    Z=2**n-1
    require(all(G[i][j]==G[j][i] and G[i][i]==0 for i in N for j in N))
    weight=[0]*(n+1)
    cuts=set()
    def isotropic(L,C):
        return all(sum(x[i]*w[i]-z[i]*v[i] for i in N if (C>>i)&1)%3==0 for (x,z),(v,w) in combinations(L,2))
    def lift(x):
        return (x,[sum(a*b for a,b in zip(row,x))%3 for row in G])
    for S in range(1<<n):
        ids=[i for i in N if S>>i&1]
        m=len(ids)
        basis=null(([G[i][j] for j in ids] for i in N if not S>>i&1),m)
        require(len(basis)==max(0,2*m-n))
        weight[m]+=3**len(basis)
        if m not in (n-h,n-h+1):continue
        L=[]
        for v in basis:
            x=[0]*n
            for j,t in zip(ids,v):x[j]=t
            L.append(lift(x))
        if m==n-h:
            require(all(isotropic(L,1<<i) for i in ids))
            continue
        failed=0
        for a in range(1,1<<(m-1)):
            C=sum(1<<i for j,i in enumerate(ids[:-1]) if a>>j&1)
            if isotropic(L,C):
                require(C.bit_count()==3 and (S^C).bit_count()==3)
                cuts.add((C,S^C))
                failed+=1
        require(failed<=1)
    for i in range(n+1):
        weight[i]-=sum(comb(n-j,i-j)*weight[j] for j in range(i))
    if index is None:
        require(not cuts)
    else:
        require(weight==[1,0,0,0,0,252,1176,3672,7794,6788])
        C,D,s=witnesses[index]
        L=[lift(list(map(int,a))) for a in s.split()]
        require(tuple(sorted((C,D))) in cuts and not null(zip(*(x for x,z in L)),3))
        require(all(x[i]==z[i]==0 for x,z in L for i in N if not ((C|D)>>i&1)))
        require(isotropic(L,C) and isotropic(L,D))
        require(len(cuts)==(12,12,66,66)[index])
    print(n,"sites, enumerator",weight,"failed",len(cuts))
    return cuts
def distinguish(G,H,A,B,k):
    # Generate exactly the maps taking the first split to a target split.
    N=range(9)
    C,D=min(A)
    blocks=lambda c,d: [[i for i in N if z>>i&1] for z in (c,d,511^c^d)]
    left=sum(blocks(C,D),[])
    totals=Counter()
    for a,b in B:
        for E,F in [(a,b),(b,a)]:
            for groups in product(*(permutations(z) for z in blocks(E,F))):
                pi=dict(zip(left,sum(groups,())))
                def image(U):
                    return sum(1<<pi[j] for j in N if U>>j&1)
                if not all(tuple(sorted((image(v),image(w)))) in B for v,w in A):continue
                T=[[H[pi[i]][pi[j]] for j in N]for i in N]
                rows=[]
                for i in N:
                    for j in N:
                        r=[0]*36
                        r[18+i]=int(i==j)
                        r[27+i]=G[i][j]
                        r[j]=-T[i][j]
                        for v in N:r[9+v]=-T[i][v]*G[v][j]
                        rows.append(r)
                L=null(rows,36)
                require(len(L)<=1)
                totals[len(L)]+=1
                for x in L:require(any((x[j]*x[27+j]-x[9+j]*x[18+j])%3!=1 for j in N))
    require(totals=={k:(432,54)[k]})
    print("Map dimension histogram",dict(totals))

def zero():
    nonzero=set(product(range(3),repeat=3))-{(0,0,0)}
    base=((1,0,0),(0,1,0),(0,0,1))
    counts=[]
    for j in range(4):
        count=0
        for other in combinations(sorted(nonzero-set(base)),j):
            t=base+other
            sums=Counter(tuple(sum(x)%3 for x in zip(*u)) for l in range(1,len(t)+1) for u in combinations(t,l))
            if (0,0,0) in sums:continue
            count+=1
            if j==3:require(tuple(-sum(x)%3 for x in zip(*t)) in t)
        counts.append(count)
    # Excluding a distinct seventh completion of a six-prefix also excludes
    # a zero-sum-free seven-prefix only if the latter is checked separately.
    def valid(t):
        for l in range(2,len(t)+1):
            for u in combinations(t,l):
                if all(sum(x)%3==0 for x in zip(*u)):return False
        return True
    counts.append(sum(valid(base+q) for q in combinations(sorted(nonzero-set(base)),4)))
    require(counts==[1,16,75,51,0])
    print("Prefixes",counts)

if __name__=="__main__":
    zero()
    G=[list(map(lambda a:list(map(int,a)),R)) for R in graphs]
    cuts=[inspect(g,i) for i,g in enumerate(G)]
    for k in (0,1):
        j=2*k
        distinguish(G[j],G[j+1],cuts[j],cuts[j+1],k)
    inspect([list(map(int,a)) for a in ("0110","1001","1002","0120")])
    for s in ("01001","0110011"):
        inspect([list(map(int,s[-i:]+s[:-i])) for i in range(len(s))])
