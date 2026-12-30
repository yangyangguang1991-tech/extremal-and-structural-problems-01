"""Independent computation by complete and incomplete elliptic integrals.
Use Python 3.11 and python-flint 0.9.0. Parameters are m=k^2 in elliptic integrals.
"""
from flint import arb,acb,ctx
ctx.prec=416
Q=arb(1)/4
pi=arb.pi()
def check(ok):
    if not ok:
        raise ArithmeticError("undecided ball")
def real(x):
    check(x.imag.contains(0))
    return x.real
def rf(a,b,c):
    return real(acb.elliptic_rf(a,b,c))
def rj(a,b,c,d):
    return real(acb.elliptic_rj(a,b,c,d))
def K(m):
    return rf(0,1-m,1)
def F(s,m):
    return s*rf(1-s*s,1-m*s*s,1)
def Pi(n,m):
    return K(m)+n*rj(0,1-m,1,1-n)/3
def Incomplete(n,s,m):
    return F(s,m)+n*s**3*rj(1-s*s,1-m*s*s,1,1-n*s*s)/3

def bracket(m,left,a,b,c):
    p=arb(a)
    q=arb(b)
    y=arb(c)
    h=arb("1e-52")
    k=arb("1e-48")
    check(0<p and p<q-h and q+h<arb(1)/2 and k<y)
    def discrepancy(x):
        v=(p/x)**2
        return m*F(2*x,v)-K(v)
    check(discrepancy(q-h)<0 and discrepancy(q+h)>0)
    x=(q-h).union(q+h)
    v=(p/x)**2
    A=Q-p*p
    B=Q-x*x
    R=(A*B).sqrt()
    M=R*Pi(4*p*p,v)/(Q*K(v))
    alpha=4*A
    def slope(u):
        theta=u/(p*p+u*u).sqrt()
        part=F(theta,1-v)
        third=Incomplete(alpha,theta,1-v)
        return (M*part-R*(part-(1-alpha)*third)/A)/x-pi/m
    check(slope(y-k)<0 and slope(y+k)>0)
    Y=(y-k).union(y+k)
    tau=((p*p+Y*Y)/(x*x+Y*Y)).sqrt()
    value=M*tau.atanh()-((B/A).sqrt()*tau).atanh()
    check(value>0 or value<0)
    check(left<(1-M)*10**40 and (1-M)*10**40<left+1)
    print(m,left,"positive" if value>0 else "negative")
    return int(value>0)
prices=[2891469199614956297698090477549236057828,1665722746712944548969742929659458021237,1076461014009217832374783284039038740969]
records=[[3,"0.433090511359964603935516076372588766588070807528274886527277328","0.43433201544644639614269029602899874042662030097939123939503449","0.536468325156427957129695664521762274586692844961992936232156243"],
[3,"0.433090511359964603935516076372588766588071007528274886527277328","0.434332015446446396142690296028998740426620489836949872386164873","0.536468325156427957129695664521762274586692728327604300581341283"],
[4,"0.330934635786598465895098125847651856619323423416362168121926905","0.335228772670456932301344820033453544870781478115186394914190861","0.334441679252639765660106787535683919399440355108894929142466707"],
[4,"0.330934635786598465895098125847651856619323623416362168121926905","0.335228772670456932301344820033453544870781657150371957801245168","0.334441679252639765660106787535683919399440284758777335846039679"],
[5,"0.266394125469075949277689366679206942680511236349557449257830408","0.271654500101599570109456028213063772362716877908697694865346322","0.250193686909381755077397315146140674480340011044775289329666282"],
[5,"0.266394125469075949277689366679206942680511436349557449257830408","0.271654500101599570109456028213063772362717053754803812009158616","0.250193686909381755077397315146140674480339953268187656871526166"]]
for i in (3,4,5):
    check({bracket(n,prices[i-3],*vals) for n,*vals in records if i==n}=={0,1})
