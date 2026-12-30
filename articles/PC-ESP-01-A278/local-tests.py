"""Use python-flint and interval arithmetic for the finite weighted test."""
from flint import arb as B, ctx
ctx.prec = 128
for n,j,m,w,v in [(3,44,100,8,27),(4,46,125,B(11)/4,B(27)/2)]:
    M = B(j)/m
    P = M/(1-M)
    d = n+1
    mu = 1/B(d)
    R = (1-mu)/(1-M) + mu/(1-(1-M)/n)
    S = mu + B(n-1)/n*(M-mu)
    g = lambda k: B(6 if n==3 else 24)/B(k*(k+n-1)).sqrt()**n
    L = 2*(d*g(2)-(d*g(2)-mu*d/2)*R/(1-mu))/(d+2)
    A = (1+2*d*S/(d+2))/((d+4)*M)
    J = {k:B(0) for k in range(2,14)}
    for k in range(2,12):
        a = B(k+n-1)/(2*k+n-1)
        U = (B(k+3)*(2*k+3)/(2*k*(k+2)**3) if n==3 else B(4)*(k+4)/(k*(k+3)**2))
        C = (2*P-(k+n)*P*P)*U
        if k==2:
            J[k] += L + (a+A*C)*g(k+1)
        else:
            J[k] += a*(1+C)*g(k+1)+(1-a)*g(k-1)
        for l,loss,t in [(1,M/(2*(1-M)**3),v/2),(2,B(13)/50*(2*P+(k+1)*P*P),w)]:
            if k>2: t=B(1)
            half = g(k+1)*U*loss/2
            J[k] -= half/t
            J[k+l] -= half*t
    for k in range(2,12):
        z = J[k]/g(k)
        assert z*(400 if k==2 else 100)>1
        print(n,k,int((z*10**8).floor().unique_fmpz()))
