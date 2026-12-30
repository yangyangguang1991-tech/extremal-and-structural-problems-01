"""Exact box proof for the excess trace estimate. Python 3.10 or later."""
from math import isqrt

def require(condition):
    if not condition:raise ArithmeticError('interval check failed')

def certify(bits,goal,den):
    N=2**bits
    S=2**42
    count=[0]*5
    scale=3*den*S
    smallest=scale
    depth=0
    todo=[((0,0,0),(N,N,N),0)]
    while todo:
        x,y,k=todo.pop()
        depth=max(depth,k)
        l=(max(x),max(x[1:]),x[2])
        u=(y[0],min(y[:2]),min(y))
        if any(a>b for a,b in zip(l,u)) or l[0]>u[1]+u[2]:
            count[0]+=1
            continue
        if 2*sum(u)<=N:
            count[1]+=1
            continue
        if N<=4*l[1] and 4*u[1]<=3*N and 16384*u[2]<=N:
            count[4]+=1
            continue
        cost=0
        for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1)):
            m=max(N//2,N-u[j])
            bot=l[i]+m+isqrt(l[i]*m)
            cost+=(S*u[j]*(N-l[3-i-j])+N*bot-1)//(N*bot)
        d=max(0,max(0,l[0]-u[2])*max(0,l[1]-u[2])-u[2]*(u[0]+u[1]))
        m=max(N//2,N-l[0])
        upper=u[1]+m+isqrt(u[1]*m)+1
        credit=S*d//(N*upper)
        entropy=sum(max(a*N,2*a*(N-b)) for a,b in zip(l,u))
        slack=3*goal*S*entropy+den*N*S*sum(l)-3*den*N*N*(cost-credit)
        if slack>=0:
            count[2]+=1
            smallest=min(smallest,slack*10**12//(scale*N*N))
            continue
        i=max(range(3),key=lambda j:u[j]-l[j])
        mid=(l[i]+u[i])//2
        if not l[i]<mid<u[i]:raise ArithmeticError((l,u,slack))
        a,b=list(l),list(u)
        a[i]=b[i]=mid
        todo.append((tuple(a),u,k+1))
        todo.append((l,tuple(b),k+1))
        count[3]+=1
    require(sum(count[:3])+count[4]==count[3]+1)
    print(bits,goal,den,*count,depth,smallest)
if __name__=='__main__':
    certify(18,7,6)
    certify(22,7,6)
