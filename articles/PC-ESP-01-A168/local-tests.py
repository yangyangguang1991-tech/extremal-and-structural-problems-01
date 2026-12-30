"""Independent integer certificates for the dimension estimates in the power-sum study."""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, prod

def bracket(d,n,digits):
    # Decimal suggests the leading digits. Only the integer comparisons are used.
    M=10**digits
    with localcontext() as ctx:
        ctx.prec=digits+26
        a=int(M*(-Decimal(d).ln()/n).exp())
    target=M**n
    if d*a**n>target:a-=1
    if d*(a+1)**n<=target:a+=1
    assert d*a**n<=target<d*(a+1)**n
    return a,a+(d*a**n!=target)

def exponent_checks():
    def u(d,n):return Q(bracket(d,n,12)[1],10**12)
    assert 1+2*u(24,4)<Q(39,20) and Q(3,2)+u(24,3)<Q(39,20)
    assert 3*u(36,3)<Q(909,1000) and Q(1,2)+u(24,2)<Q(19,20)
    assert Q(1,2)+2*u(120,3)<Q(906,1000)
    assert 5*u(120,5)<Q(48,25)
    b=u(120,4)
    assert max(4*b,3*b+1,2*b+Q(4,3))<Q(969,500)
    assert u(5040,6)<Q(121,500)
    e=sum(Q(1,factorial(k))for k in range(10))+Q(11,10*factorial(10))
    assert 3*(1-u(16,3))-4*e/7>Q(1,4)
    assert Q(3,2)-e/2>Q(7,50)
    assert Q(19,20)>u(24,2)+Q(1,2)
    assert 2-1/(8+Q(1,20))==Q(302,161)
    assert [z for z in combinations(range(1,7),4) if prod(z)<36]==[(1,2,3,4),(1,2,3,5)]
    print("Small dimensions and the conjugate endpoint passed")

def evaluate(r,t,k):
    M=10**k
    terms=[bracket(2**i,t-r//2+i,k) for i in range(1,r//2)]
    a=bracket(factorial(r),2*t-1,k)
    return tuple(sum(M-max(row[j],a[j])for row in terms)-t*a[j] for j in (1,0))

def checks():
    exponent_checks()
    for nodes in combinations(range(-4,9),4):
        # Determinant of the Lagrange basis sent to the leading coefficients.
        den=[prod(x-y for y in nodes if x!=y) for x in nodes]
        for p in range(4):
            assert sum(Q(x**p,d)for x,d in zip(nodes,den))==int(p==3)
    print("Four-block tests",len(list(combinations(range(-4,9),4))))
    for r,t,b in [(12,7,4282912),(16,10,4318199),(20,13,5380341),
                  (40,30,4363242),(100,87,2079013),(400,411,3398200)]:
        assert evaluate(r,t,7)[0]==b
        lo,hi=evaluate(r,t,12)
        assert lo>=100000*b and hi-lo<=t+r//2-1 and 20*lo>10**12
        print("Score times 10^12",r,t,lo,hi)
        nxt=t+1
        while True:
            lo,hi=evaluate(r,nxt,9)
            if 20*hi<=10**9:break
            assert 20*lo>10**9
            nxt+=1
        print("Last integer passing the score at 1/20",r,nxt-1,
              "first failing upper numerator over 10^9",hi)
if __name__=="__main__":
    if not __debug__:raise SystemExit("Run with assertions enabled")
    checks()
