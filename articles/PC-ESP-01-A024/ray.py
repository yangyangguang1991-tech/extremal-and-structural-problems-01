"""Rational checks for the inverse-map slope and the local radii. Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt

SLICES=[[300,198,230],[320,211,350],[350,231,517],[400,262,768],[450,292,992],[500,320,1198],[550,348,1390],[600,374,1573],[650,401,1749],[700,427,1920],[800,480,2251],[900,533,2575],[1000,588,2894],[1100,643,3211],[1200,700,3526],[1350,789,3998],[1500,880,4470],[1700,1006,5098],[2000,1203,6041],[2250,1375,6826],[2500,1553,7612],[3000,1923,9183],[3500,2310,10753],[4000,2711,12324],[5000,3543,15466],[6000,4406,18607],[8000,6190,24891],[10000,8026,31174],[15000,12732,46882],[20000,17529,62590],[30000,27248,94006],[50000,46902,156837],[80000,76590,251085],[120000,116324,376749]]
RADII=[[60,65,831,5,2,16,5891],[65,70,830,5,1,15,5671],[70,80,827,5,5,15,5593],[80,100,822,6,4,14,5289],[100,125,817,5,2,12,4870],[125,150,813,5,7,11,4658],[150,200,801,6,3,10,4167],[200,250,794,5,9,9,3845],[250,300,787,5,7,8,3646],[300,400,766,6,1,7,2995],[400,500,755,5,8,7,2720],[500,600,744,5,2,6,2269],[600,700,733,5,4,6,2095],[700,800,723,5,6,6,2022],[800,900,714,6,5,6,2023],[900,950,717,5,6,6,1969],[950,963,721,5,6,6,1843]]

def require(ok,what):
    if not ok:raise ArithmeticError(what)

W=10**32
def down(a):return Q((a*W)//1,W)
def up(a):return -down(-a)
def series(a):
    require(-Q(1,2)<=a<=Q(1,2),"argument")
    t=sum((-1)**k*a**(2*k+1)/(2*k+1) for k in range(25))
    v=t-a**51/51
    return down(min(t,v)),up(max(t,v))
a,b=series(Q(1,5))
c,d=series(Q(1,239))
P=16*a-4*d
R=16*b-4*c
require(P>3 and R<Q(22,7) and R**2/3<Q("3.29"),"pi")

def angle(t):
    if t>1:
        a,b=angle(1/t)
        return down(P/2-b),up(R/2-a)
    if t>Q(1,2):
        a,b=series((t-1)/(t+1))
        return down(P/4+a),up(R/4+b)
    return series(t)

def expbd(t,round_up=False):
    f=up if round_up else down
    v=t/2**62
    require(0<=v<1,"exponential")
    w=f(1/(1-v) if round_up else 1+v)
    for _ in range(62):w=f(w*w)
    return w

def slice_bound(r):
    s,y,u=[Q(v,1000) for v in r]
    A=expbd(P*s)
    X=down((A-1/A)/2)
    U=down(P/2*X*(A*A-1)/(A*A+1))
    require(X>1 and U>expbd(u,True),("periodic",r))
    B=expbd(P*y)
    C=expbd(R*y,True)
    Y=up((C-1/C)/2)
    H=down(1-2*y*angle(1/(2*y))[1])
    require(H>0 and Y<U*H and Y<P*y*X,("axis",r))
    D=up(R*(B*B+1)/(B*B-1))
    require(P*(C*C+1)/(C*C-1)>1/y,"increasing")
    return y,down(u*angle(P/(2*u))[0]),D

def check_all():
    base=[slice_bound(row) for row in SLICES]
    angles=[]
    for n in range(1,31):
        tails=[angle(Q(row[0],1000*n)) for row in SLICES]+[(P/2,R/2)]
        dif=[down((t[0]-s[1])*2/R) for s,t in zip(tails,tails[1:])]
        require(min(dif)>0,"slices")
        angles.append(dif)
    def slope(l,g):
        p=1+g
        x=1-l
        vals=[down(w/(p*d+(3-p)/y)) for y,w,d in base]
        z=0
        for n,weights in enumerate(angles,1):
            increment=down(sum(v*u for v,u in zip(vals,weights)))
            z+=down(2*(Q(1,n*n)-1/(n+x*increment)**2)/x)
        return z
    whole=slope(Q(0),Q(1))
    require(whole>Q(3,5),whole)
    print("Universal coefficient in millionths",int(whole*10**6))
    left=60
    for j,k,a,m,b,r,jump in RADII:
        require(j==left and j<k<1000 and Q(b,10**r)>=Q(2,10**16),"coverage")
        left=k
        l,g,A,t,y=Q(j,1000),Q(k,1000),Q(a,1000),Q(jump,10000),Q(b,10**r)
        calc=slope(l,g)
        require(calc>A,("curvature",j,calc))
        E=g*(Q("3.29")-A*(1-g))
        L=Q(isqrt((l*10**36)//1),10**18)
        C=up(12*m*(1+R/2)/L)
        require(C*y<1 and (C*y)**j < (t*(1-g)/(R+2*g))**1000,("residual",j))
        B=Q(1+isqrt((E*(1+(1-l)/m)*10**36)//1),10**18)
        loss=E/m+2*B*t+(1-l)*t*t+(12*R**2/L+12)*y/(1-g)+44*y*y/(1-g)
        gap=A*(1+l)-loss
        require(gap>Q(1,1000),("gap",j,gap))
        print(j,k,int(calc*10**6),int(gap*10**6),b,r)
    require(left==963,"last interval")
if __name__=="__main__":check_all()
