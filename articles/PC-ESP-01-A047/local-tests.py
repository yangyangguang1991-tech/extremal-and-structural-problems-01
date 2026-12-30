"""Exact endpoint and purity checks. No source program is imported."""
from fractions import Fraction as Q

def check(q):
    if not q:raise ArithmeticError("failed comparison")
def purity(a):
    d=len(a)
    n=0
    for h in range(d):
        col=[a[j]*a[j^h] for j in range(d)]
        m=1
        while m<d:
            for j in range(d):
                if not j&m:col[j],col[j+m]=col[j]+col[j+m],col[j]-col[j+m]
            m*=2
        n+=sum(c**4 for c in col)
    return Q(n,d*sum(c*c for c in a)**4)

def constants():
    rho,w=Q(99,100),Q(21,100)
    d=14*rho**4-Q(7,6)*w**4-28*w*w
    check(d==Q('12.211275195') and d>Q(61,5))
    lead=8*(rho**7-w**7)-56*w**3-168*w**5
    check(lead>6)
    print("Derivative bounds",d,lead)
    x=Q(1,25)
    check(1-Q(25,26)**4<Q(1539,10000))
    check(Q(1539,10000)==4*Q(1,20)*Q(19,20)*Q(9,10)**2)
    check(6-4*Q(61,5)*w**3>=Q(11,2))
    check(56**2*Q(4,3)**3/7<Q(163,5)**2)
    check(Q(1,10)+Q(2,3)*x*x <= Q(8,25)**2)
    for k,c,D,m,b,b2 in [(14,Q(1,2),Q(61,5),Q(163,5),Q(22,5),Q(7,90)),
                         (6,Q(8,25),12,Q(448,9),5,Q(1,10))]:
        bracket=(14+112*x)/(k//2)+m*c/5+Q(224,9)*c*c
        check(D-bracket>=b2 and Q(11,2)-k*bracket*4*x*x>=b)
        print("Square term",k,"bracket",bracket,"margins",Q(11,2)-k*bracket*4*x*x,D-bracket)
    a=[60,7,6,5,4,3,2,2,1]+7*[0]
    check(purity(a)==Q(7035375557317,8187138146304))
    print("Rank nine",purity(a))
    check(155+Q(2,7)<=Q(625,4)<156+Q(2,7))

if __name__=="__main__":
    constants()
