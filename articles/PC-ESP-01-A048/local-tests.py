"""Exact endpoint and orbit checks. No source program is imported."""
from itertools import combinations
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

def representatives(E):
    # Normalize the mask to zero at an affine basis by removing an affine function.
    span={0}
    extra=[]
    for t in E:
        if t+32 in span:
            extra.append(t)
        else:
            span|={a^(t+32) for a in span}
    # Repeated differences must have equal signs on the paired endpoints.
    pairs=list(combinations(E,2))
    result=[]
    for m in range(1<<len(extra)):
        switched={v for j,v in enumerate(extra) if (m>>j)&1}
        seen={}
        for i,j in pairs:
            v=(i in switched)^(j in switched)
            if seen.setdefault(i^j,v)!=v:break
        else:
            result.append(sorted(switched))
    return result

def orbits():
    a=[200,10,10,10,9,8,8,8,7,6,6,6,5,5,5,4,3,2]+[0]*14
    b=a.copy()
    b[16],b[18]=b[18],b[16]
    c=b.copy()
    c[16],c[17]=c[17],c[16]
    def phi(i):
        return (i&28)^((i&1)<<1)^((i&2)>>1)^(i>>4)
    check(sorted(map(phi,range(32)))==list(range(32)) and c==[a[phi(i)] for i in range(32)])
    check(sum(v*v for v in a[1:])==834)
    checks={}
    for name,w in [('A',a),('B',b)]:
        for h in range(1,32):
            E=[i for i in range(32) if i<i^h and w[i]!=w[i^h]]
            masks=representatives(E)
            check(masks[0]==[])
            if len(masks)>1:
                checks[name,h]=E
                check(len(masks)==2 and len(masks[1])==1)
                print("Direction",name,h,"labels",E,"nontrivial normalized mask",masks[1])
    D=[0,4,8,13,16,17]
    check(checks=={('A',2):D,('B',2):D,('B',1):[0,4,8,14,16,18]})
    value=Q(320166152309275163,347534329548848642)
    count=[0,0]
    for m in range(64):
        s=a.copy()
        for k,y in enumerate(D):
            if (m>>k)&1:s[y],s[y^2]=s[y^2],s[y]
        check(purity(s)==value)
        tag=0
        for j,v in enumerate(s):
            if s.count(v)==1:tag^=j
        check(tag==2-2*(m.bit_count()%2))
        count[tag//2]+=1
    print("Reduced directions",62,"single coset",62-len(checks))
    print("Rank eighteen",value,"by zero and nonzero sum",count)

if __name__=="__main__":
    constants()
    orbits()
