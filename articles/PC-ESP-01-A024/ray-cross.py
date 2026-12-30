"""Second check via Arb balls, telescoping the harmonic-measure integrals.
Tested with CPython 3.11 and python-flint 0.9.0.
"""
from flint import arb as A,ctx
ctx.prec=160
pi=A.pi()
slices=[[300,198,230],[320,211,350],[350,231,517],[400,262,768],[450,292,992],[500,320,1198],[550,348,1390],[600,374,1573],[650,401,1749],[700,427,1920],[800,480,2251],[900,533,2575],[1000,588,2894],[1100,643,3211],[1200,700,3526],[1350,789,3998],[1500,880,4470],[1700,1006,5098],[2000,1203,6041],[2250,1375,6826],[2500,1553,7612],[3000,1923,9183],[3500,2310,10753],[4000,2711,12324],[5000,3543,15466],[6000,4406,18607],[8000,6190,24891],[10000,8026,31174],[15000,12732,46882],[20000,17529,62590],[30000,27248,94006],[50000,46902,156837],[80000,76590,251085],[120000,116324,376749]]
rows=[[60,65,831,5,2,16,5891],[65,70,830,5,1,15,5671],[70,80,827,5,5,15,5593],[80,100,822,6,4,14,5289],[100,125,817,5,2,12,4870],[125,150,813,5,7,11,4658],[150,200,801,6,3,10,4167],[200,250,794,5,9,9,3845],[250,300,787,5,7,8,3646],[300,400,766,6,1,7,2995],[400,500,755,5,8,7,2720],[500,600,744,5,2,6,2269],[600,700,733,5,4,6,2095],[700,800,723,5,6,6,2022],[800,900,714,6,5,6,2023],[900,950,717,5,6,6,1969],[950,963,721,5,6,6,1843]]
def check(b):
    if not b:raise ArithmeticError("inconclusive enclosure")
def prefix(p):
    last=A(0)
    delta=[]
    for si,yi,ui in slices:
        s,y,u=[A(k)/1000 for k in (si,yi,ui)]
        z=pi*s
        lat=pi*y
        check(z.sinh()>1 and lat.sinh()/lat<z.sinh())
        w=(pi*z.sinh()**2/(2*z.cosh())).log()
        check(w>u)
        check((lat.sinh()/(1-2*y*(1/(2*y)).atan())).log()<w)
        d=y/(3+p*(lat/lat.tanh()-1))
        j=d*u*(pi/(2*u)).atan()
        delta.append((s,j-last))
        last=j
    return delta
def lower(l,g):
    h=1-l
    jumps=prefix(1+g)
    bounds=[]
    for n in range(30,0,-1):
        v=sum(t*(n/s).atan() for s,t in jumps)*2/pi
        check(v>0)
        bounds.append(2*v*(2*n+h*v)/(n*(n+h*v))**2)
    return sum(bounds)
def run():
    q=lower(A(0),A(1))
    check(q>A("0.603269"))
    print("Whole range",q.str(16))
    last=60
    for i,j,d,m,n,k,t in rows:
        check(last==i and j>i)
        last=j
        l,g,x,D,Y,b=A(i)/1000,A(j)/1000,1-A(j)/1000,A(d)/1000,A(n)/10**k,A(t)/10000
        gap=lower(l,g)
        check(gap>D and D>A("0.7"))
        check(n*10**16>=2*10**k and Y<A("0.00001"))
        c=6*m*(pi+2)/l.sqrt()
        check(c*Y<1)
        error=(pi+2*g)*((c*Y).log()*l).exp()
        check(error<b*x)
        h=g*(A("3.29")-x*D)
        tail=(12*(1+pi*pi/l.sqrt())+44*Y)*Y/x
        loss=h/m+b*(2*(h*(1+(1-l)/m)).sqrt()+(1-l)*b)+tail
        slack=D*(1+l)-loss
        check(slack>A("0.001"))
        print(i,j,gap.str(12),slack.str(12))
    check(last==963)
if __name__=="__main__":run()
