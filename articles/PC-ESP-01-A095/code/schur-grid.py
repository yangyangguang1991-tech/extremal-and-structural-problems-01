"""Independent arithmetic checks for two restricted Schur estimates."""
import json
from math import comb

def check(test):
    if not test:
        raise ArithmeticError("failed identity")

def data(k,s):
    p=s-1
    C,D=comb(s,2),comb(p,2)
    t=k+C
    M=k+D-1
    U=k*t+C
    T=U+M
    B=(k-1)*t+D
    G=k*T+C
    N=G+2*M+B
    check(N==k**3+(C+2)*k**2+(2*C+D)*k+C+2*D-2-p)
    check(G+U+k-2+comb(s-2,2)==N+s)
    check(G-2*M-B==(k*k-k+1)*t+(k+1)*C+(k-2)*M-D>0)
    check(t<=k*(t-1)<U and k*(U-1)<G and k*(T-1)<G)
    check((k-1)*(t-1)<B)
    return [1,t,U,T,G,G+M,G+M+B,N]

def inspect(k,s):
    ends=data(k,s)
    n=ends[-1]
    colors=[-1]
    for lo,hi,c in zip(ends,ends[1:],[0,1,0,2,0,1,0]):
        colors.extend([c]*(hi-lo))
    check(len(colors)==n)
    for c in range(3):
        support=[x for x in range(1,n) if colors[x]==c]
        target=sum(1<<x for x in support)
        # Bit i in dp[j][u] records a sum i from j terms and
        # min(number of distinct terms, s) equal to u.
        dp=[[0]*(s+1) for _ in range(k+1)]
        dp[0][0]=1
        mask=(1<<n)-1
        for x in support:
            for count in reversed(range(k)):
                for distinct,bits in enumerate(dp[count]):
                    if not bits: continue
                    for copies in range(1,k-count+1):
                        new=(bits<<(x*copies))&mask
                        if not new: break
                        dp[count+copies][min(s,distinct+1)] |= new
        check(dp[k][s]&target==0)
    return n-1

def recurrence(s,r):
    p=s-1
    C,D=comb(s,2),comb(p,2)
    A,H=[1],[0]
    b=C+D-1
    for j in range(1,r+1):
        A,H=[C+H[0]]+[A[z-1]+(H[z] if z<len(H) else 0) for z in range(1,len(A)+1)], \
            [2*H[0]-A[0]+D]+[(2*H[z] if z<len(H) else 0)+A[z-1]-(A[z] if z<len(A) else 0) for z in range(1,len(A)+1)]
        check(A[0]-H[0]==1+j*p and A[1:]==H[1:])
        check(A[-1]==1 and A[-2]==C+j-1)
        if j>=3:b+=C+j-2
        if j>=2:check(A[-3]==b)
        if j==3:check(A[0]==C+2*D-2-p)
    return A

def main():
    tests=0
    for s in range(3,17):
        p=s-1
        C,D=comb(s,2),comb(p,2)
        recurrence(s,12)
        for k in range(s,s+20):
            _,t,U,T,G,g1,g2,N=data(k,s)
            M,B=g1-G,g2-g1
            check((k-p)*t+sum(t+i for i in range(1,p))==B)
            check(k-p+sum(range(2,p+1))==M)
            for i in range(p+1):
                for h in range(7):
                    v=2*C+s-2+h
                    R=i+p*(C+s-2)+h*(C-1)
                    l=U+i+h*M
                    check((k-p)*t+sum(t+j for j in range(1,p))+t+p+i+h*M==l)
                    check((k-p)*(2*k+v)+sum(t+j for j in range(p-1))+t+p-1+R==l+B)
                    tests+=2
    sizes=[inspect(k,s) for s in range(3,6) for k in range(s,7)]
    print(json.dumps({"chain_identities":tests,"recursions_through":12,
                      "direct_colorings":len(sizes),"maximum_length":max(sizes)},
                     sort_keys=True))

if __name__=="__main__":
    main()
