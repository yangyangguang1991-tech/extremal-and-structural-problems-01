"""Exact sum supports by multiplicity, number of distinct elements and total."""
from math import comb
def excludes(color,k,s):
    # Limit to target totals inside this same color.
    top=max(color)
    mask=(1<<(top+1))-1
    targets=sum(1<<x for x in color)
    P=[[0]*(s+1) for i in range(k+1)]
    P[0][0]=1
    for v in set(color):
        # add the same value h times, drawing from the earlier support
        for i in range(k-1,-1,-1):
            for j in range(min(s,i)+1):
                x=P[i][j]
                if x:
                    for h in range(1,min(k-i,top//v)+1):
                        P[i+h][min(j+1,s)]|=(x<<(v*h))&mask
    assert not targets&P[k][s]
def check(k,s):
    C=comb(s,2);D=comb(s-1,2);p=s-1
    t=k+C;U=k*t+C;M=k+D-1;T=U+M;B=(k-1)*t+D;G=k*T+C
    N=G+2*M+B
    assert N==k**3+(C+2)*k*k+(2*C+D)*k+C+2*D-2-p
    assert G+U+k-2+comb(s-2,2)==N+s
    colors=[[],[],[]]
    cut=[1,t,U,T,G,G+M,G+M+B,N]
    for l,r,i in zip(cut,cut[1:],[0,1,0,2,0,1,0]):colors[i].extend(range(l,r))
    for c in colors:excludes(c,k,s)
    for i in range(p+1):
        for h in range(7):
            a=t+p+i+h*M
            expected=C+2*p+i+h*(C-1)
            assert a-(1+h)*k+p*(1+h)==expected
            assert (k-p)*t+sum(range(t+1,t+p))+a==U+i+h*M
            v=2*C+s-2+h;R=i+p*(C+s-2)+h*(C-1)
            assert (k-p)*(2*k+v)+sum(range(t,t+p-1))+t+p-1+R==U+i+h*M+B
for k in range(3,10):
    for s in range(3,k+1):check(k,s)
print('All 28 three-color tests and the two quadratic families passed.')
