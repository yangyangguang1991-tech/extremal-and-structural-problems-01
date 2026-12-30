"""Exact implicit Taylor series from paired flips, through total degree four."""
from fractions import Fraction as Q
from itertools import product

def check(ok):
    if not ok:
        raise ArithmeticError("Taylor coefficient mismatch")

masks = [(8,8,3),(9,7,3),(1,15,3),(12,12,2),(13,11,2),(1,7,3)]
def table(a,b,c,e,h,t,u,v,w):
    return [0,h,a,t,u,u,v,c,t,a,w,b,v,c,e,e]

def values(jets,n):
    # Coefficient of t**n in exp(i sum_j d_j t**j), by logarithmic differentiation.
    out = []
    for m,h,k in masks:
        acc = Q(0)
        for x in range(16):
            y = m^x
            d = [Q(row[x]-row[y]) for row in jets]
            re,im = [Q(1)],[Q(0)]
            for j in range(1,n+1):
                re.append(-sum(r*d[r]*im[j-r] for r in range(1,j+1))/j)
                im.append(sum(r*d[r]*re[j-r] for r in range(1,j+1))/j)
            l = (k+2*bin(h&x).count("1")+int(x==0)-int(y==0))%4
            acc += (re[n],-im[n],-re[n],im[n])[l]
        out.append(acc/2)
    return out

def solve(rhs):
    J = [[-2,1,-2,0,0],[-1,-1,-2,2,2],[-1,-1,-2,-1,1],
         [-1,-1,-2,0,1],[-1,1,-2,0,0]]
    M = [list(map(Q,r))+[s] for r,s in zip(J,rhs)]
    for j in range(5):
        i = next(k for k in range(j,5) if M[k][j])
        M[i],M[j] = M[j],M[i]
        M[j] = [x/M[j][j] for x in M[j]]
        for k in range(5):
            if k!=j:
                M[k] = [x-M[k][j]*y for x,y in zip(M[k],M[j])]
    return [r[-1] for r in M]

cnt = 0
for d0 in product(range(5),repeat=4):
    if sum(d0)!=4:
        continue
    a,b,c,e = map(Q,d0)
    d = a-b
    q1 = c*(a-c/2)
    q2 = -2*d*(d-e)+c*(-2*a+3*b+e)-7*c*c/4
    q3 = c*(2*d+3*c/2)
    N = q3-q2
    jets = [[0]*16]
    for n in range(1,5):
        params = d0 if n==1 else (0,)*4
        jets.append(table(*params,*([0]*5)))
        r = values(jets,n)
        h,t,u,v,w = solve([r[0]-x for x in r[1:]])
        jets[n] = table(*params,h,t,u,v,w)
        S = values(jets,n)
        check(len(set(S))==1)
        if n==1:
            check((h,t,u,v,w)==(a,a-c,b+e-a-c/2,c,b-c))
            check(S[0]==-c)
        if n==2:
            check((h,t,u,v,w)==(0,-q2+2*q3,-q1/2-q2/2+q3,q2-q3,-2*q2+3*q3))
            check(S[0]==-a*a/2+2*d*c+3*c*c/2)
        A,B,C,_ = params
        H,D = h-A,w-t+v-B+A-C
        if n<4:
            check((H,D)==(0,0))
        else:
            check(D==N*c*c/2)
            check(H==N*(d*d+(c-e)**2-(d+3*c/2-e)**2-c*c)/2)
    cnt += 1
check(cnt==35)
print("All implicit jets through order four verified on",cnt,"simplex nodes.")
