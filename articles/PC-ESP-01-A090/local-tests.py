"""Integer cross-check of the Schur argument. CPython 3.10 or later."""
from itertools import combinations
THRESHOLD_ONLY = False

def C(n):
    return n*(n-1)//2

def target(s,k):
    return k*(k+C(s))+C(s)+k-1+C(s-1)

def bound(s,k,b):
    return C(b+1)+k-s+(s-b)*(k*(b+1)+C(s))+C(s-b)

def solve(s,k):
    # One integer per distinct-count, with guarded fields for extra copies.
    n=target(s,k)
    d=k-s
    stride=2*n+1
    unit=(1<<(n+1))-1
    lanes=sum(unit<<(r*stride) for r in range(d+1))
    free0=unit-1
    zero=(1,)+(0,)*s
    def add(R,pts):
        R=list(R)
        while pts:
            t=pts&-pts
            v=t.bit_length()-1
            pts-=t
            for i in range(s,0,-1):
                u=(R[i-1]<<v)&lanes
                while u:
                    R[i]|=u
                    u=(u<<(stride+v))&lanes
        return tuple(R)
    def search(a,b,A,B,R,S):
        while a or b:
            A|=a
            B|=b
            R,S=add(R,a),add(S,b)
            x=S[-1]>>(stride*d)
            y=R[-1]>>(stride*d)
            if x&B or y&A or x&y: return 1
            a,b=x&~A,y&~B
        free=free0&~(A|B)
        assert free,(s,k,A,B)
        v=free&-free
        return 1+search(v,0,A,B,R,S)+search(0,v,A,B,R,S)
    return search(2,0,0,0,zero,zero)

def rad(s,e):
    return (s+1)//2+e+2+(2*e+s-3)//(s-3)

def small():
    count=nodes=0
    for s,h in enumerate([9,10,11,12,14],3):
        assert 6*s*s-14*s+11*h+1<=target(s,h)
        assert 11<=2*h+C(s)+1
        assert (s-1)**2*(h-s-1)>=h-1+C(s-1)
        for b in range(1,s):
            assert (s-b+1)*(C(s)+h*(1+b))+h*(s+b)<=target(s,h)
            assert (s-b+1)*(1+b)+s+b<=2*h+C(s)+1
        for k in range(s+(s>=5),h):
            assert max(bound(s,k,b) for b in range(1,s))<=target(s,k)
            nodes+=solve(s,k)
            count+=1
    print('Small pairs and closed tree size',count,nodes)
    assert (count,nodes)==(28,27182)

def actual(s,k,b,N):
    n=s+b
    m=s-b
    d=k-s
    allpts=set(range(1,n+1))
    short=dense=0
    for B in combinations(range(1,n),b):
        A=sorted(allpts.difference(B))
        c=[sum(A)+(d-1)*A[0]+v for v in A]
        W=sum(B)+d*B[0]+sum(c[:m])
        assert n<c[0] and W<=N
        # Translate differences rather than enumerate triples.
        X=A[1:] if d>1 or THRESHOLD_ONLY else A
        shifts={z-x for z in A for x in X}
        choices=[j for j,y in enumerate(A) if any(y-v in shifts for v in B)]
        used=False
        for j in choices:
            h=sum(B)+(d-1)*B[0]+2*c[j]
            other=(c[:j]+c[j+1:])[:m-1]
            if h+sum(other)<=N:
                short+=1
                used=True
                break
            for e in range(1,m):
                lo=k*(n+1+rad(s,e))
                upper=min(c[0]-1,(N-h-sum(other[:-e]))//e)
                if lo<=W<=k*(upper-rad(s,e)):
                    dense+=1
                    used=True
                    break
            if used:break
        if not used:
            assert not THRESHOLD_ONLY and A==list(range(1,2*s,2)),(s,k,b,A)
    return short,dense

def middle():
    pairs=total=holes=hard=short=dense=0
    for s in range(8,501):
        for k in range(s+1,2*s):
            d=k-s
            T=target(s,k)
            vertex=((s-1)*(2*k-2-s)+2*(k-1))//(4*(k-1))
            assert 1<=vertex<s
            N=max(T,bound(s,k,vertex))
            if THRESHOLD_ONLY and N>T: continue
            assert 6*s*s-14*s+11*k+1<=N
            pairs+=1
            total+=s-1
            for b in range(1,s):
                m,a=s-b,s+b
                L=k*(1+b)+C(s)
                D=C(b+1)+d+m*L+C(m)
                assert D<=N
                if (m+1)*L+k*a<=N:continue
                assert b*m>=d-1
                cost=D+L+a-2-N
                if cost<=0:continue
                ok=False
                if b*(m-1)>=d:
                    for e in range(1,m):
                        if b*(m-e)<d-1:break
                        R=rad(s,e)
                        # Clear all floors and ceilings in the two tests.
                        J=(N+k-1)//k+R
                        if N-L-2*a+m+2<k*(a+1+R):break
                        if (m+1)*J<=N-k*a and e*(L-J)>=cost:
                            ok=True
                            break
                if ok:holes+=1
                else:
                    hard+=1
                    x,y=actual(s,k,b,N)
                    short+=x
                    dense+=y
    data=(pairs,total,holes,hard,short,dense)
    print('Pairs, triples, uniform distance, explicit triples, short and dense prefixes',*data)
    assert data==((100749,33416790,24151,33,6464,510) if THRESHOLD_ONLY else
                  (124729,41541659,768918,54,48100,1069))

if __name__=='__main__':
    small()
    middle()
