"""Independent off-diagonal checks. Rows are the claims from unequal.cjs."""
rows=[[4,3,33,39,187],[5,3,48,49,371],[5,4,66,76,655],[6,3,66,66,601],[6,4,90,93,1273],[6,5,115,130,1745],[7,3,87,87,925],[7,4,118,118,1929],[7,5,150,156,3465],[7,6,186,204,6193],[8,3,111,111,1345],[8,4,150,150,2793],[8,5,190,190,5905],[8,6,231,241,11671],[8,7,280,303,23243],[9,3,138,138,1895],[9,4,186,186,4265],[9,5,235,235,9017],[9,6,285,285,20785],[9,7,340,351,43537],[9,8,400,430,88127],[10,3,168,168,2813],[10,4,226,226,6337],[10,5,285,285,14163],[10,6,345,345,33775],[10,7,406,409,77579],[10,8,477,496,163107],[10,9,549,587,337171],[11,3,201,201,4143],[11,4,270,270,9285],[11,5,340,340,22047],[11,6,411,411,54195],[11,7,483,483,129459],[11,8,561,563,294067],[11,9,645,670,625233],[12,3,237,237,5921],[12,4,318,318,13511],[12,5,400,400,33649],[12,6,483,483,85269],[12,7,567,567,210985],[12,8,652,652,502251],[13,3,276,276,8337],[13,4,370,370,19495],[13,5,465,465,50467],[13,6,561,561,131849],[13,7,658,658,337615],[14,3,318,318,11681],[14,4,426,426,27731],[14,5,535,535,74207],[14,6,645,645,200125],[14,7,756,756,529371]]
def C(n):
    return n*(n-1)//2
def extend(p,q,low):
    L=sum(range(low+1,low+p+1))
    D=sum(range(1,low+1))+sum(range(L,L+q-low))
    t=sum(range(low+1,low+p)) if sum(range(L-p,L))<D else 0
    return D,D+t
def force(p,q,n):
    # A state contains attainable subset sums. Add the largest pending forced value.
    # For an unforced choice handle both children with a stack.
    mask=(2<<n)-2
    stack=[([1]+[0]*p,[1]+[0]*q)]
    seen=0
    def insert(a,k):
        for i in range(len(a)-1,0,-1):
            a[i]|=(a[i-1]<<k)&mask
    while stack:
        summ=stack.pop()
        seen+=1
        while True:
            R,B=summ
            if (R[-1]&R[1]) or (B[-1]&B[1]) or (R[-1]&B[-1]):
                break
            unm=mask&~(R[1]|B[1])
            if not unm:
                raise AssertionError(('avoiding assignment',p,q,n,R[1]))
            required=unm&(R[-1]|B[-1])
            if required:
                k=required.bit_length()-1
                insert(B if (R[-1]>>k)&1 else R,k)
                continue
            k=(unm&-unm).bit_length()-1
            b=B.copy()
            insert(b,k)
            stack.append((R.copy(),b))
            insert(R,k)
            stack.append((R,B))
            break
    return seen
total=0
for u,v,N,W,t in rows:
    lo=list(zip(*(extend(p,q,b) for p,q in ((u,v),(v,u)) for b in range(q))))
    assert max(lo[0])==N and max(lo[1])==W
    nodes=force(u,v,W)
    assert nodes==t,(u,v,nodes,t)
    total+=nodes
    print(u,v,N,W,nodes)
assert len(set((a,b) for a,b,*_ in rows))==51
assert total==4245765
print('Cases, improvements, exhausted states',len(rows),sum(n<w for _,_,n,w,_ in rows),total)
