"""Independent strip checks by summation by parts. Python 3.11, python-flint 0.9.0."""
from flint import arb as A,ctx
ctx.prec=160
pi=A.pi()
radii=[[60,65,4,6,15,68547],[65,70,3,3,14,65589],[70,80,3,1,13,63595],[80,100,4,9,13,62353],[100,125,3,3,11,56855],[125,150,3,8,10,54638],[150,200,3,3,9,48135],[200,250,3,7,8,45969],[250,300,3,4,7,42206],[300,400,3,8,7,37399],[400,500,3,4,6,32602],[500,600,3,1,5,28453],[600,700,3,2,5,27492],[700,800,0,3,5,550],[800,900,0,9,5,640],[900,950,0,2,4,650],[950,963,0,3,4,680]]

def check(ok):
    if not ok:raise ArithmeticError('inconclusive ball comparison')
def point(s,left,right,steps=3):
    e=((2*pi*s).exp()-1)/2
    check(e>1 or e<1)
    u=e.log()/2*(left if e>1 else right)
    tilt=2-right
    # B is measured in units of pi times the original height.
    t=A(0)
    for _ in range(steps):
        z=t.sinh()/t if t>0 else A(1)
        t=(1+2*(u+tilt*z.log()).exp()).log()/2
    m=1-(-2*t).exp()
    k=tilt*(1/t.tanh()-1/t)
    check(k<1)
    bb=m*(2-(1-m)*k)/(2-k)/(2*pi)
    arg=pi*(2-left)/2
    length=arg.sin()
    if u>0:
        more=u*(arg/u).atan()
        check(more>length or more<length)
        if more>length:length=more
    return bb*length
def fine_grid():
    nodes = [A(i)/96 for i in range(1,97)]
    nodes += [A(i)/24 for i in range(25,73)]
    nodes += [A(i)/6 for i in range(19,49)]
    nodes += [A(i)/2 for i in range(17,33)]
    nodes += list(map(A,range(18,65,2))) + list(map(A,[80,100,140,200,400]))
    check(len(nodes)==219 and all(a<b for a,b in zip(nodes,nodes[1:])))
    table=[[(k/s).atan() for s in nodes]for k in range(1,49)]
    coeff=[]
    for j in range(96):
        a=1+A(j)/96
        b=1+A(j+1)/96
        vals=[A(0)]+[point(s,a,b,8) for s in nodes]
        delta=[hi-lo for lo,hi in zip(vals,vals[1:])]
        value=A(0)
        for n in range(48,0,-1):
            d=2*sum(x*y for x,y in zip(delta,table[n-1]))/pi
            check(d>0)
            value+=2*d*(2*n+d)/((2-a)*(n*(n+d))**2)
        check(value>A(2613)/2500)
        coeff.append(value)
    check(all(t>coeff[0] for t in coeff[1:]))
    print('Fine mesh',len(coeff),'cells. Smallest coefficient at cell 0.')
    print('F',coeff[0].str(18))
def run():
    grid=[A(j)/32 for j in range(1,33)]+[1+A(j)/8 for j in range(1,17)]
    grid+=[3+A(j)/2 for j in range(1,11)]+[A(10),A(12),A(14),A(16)]
    angles=[[(n/s).atan() for s in grid] for n in range(1,25)]
    for i in range(32):
        p=(A(32)+i)/32
        values=[A(0)]+[point(s,p+A(0),p+A(1)/32) for s in grid]
        diff=[b-a for a,b in zip(values,values[1:])]
        total=A(0)
        for n in range(24,0,-1):
            d=sum(a*w for a,w in zip(diff,angles[n-1]))*2/pi
            check(d>0)
            total+=2*d*(2*n+d)/(n*(n+d))**2
        gap=total/(2-p)
        check(gap>A(51)/50)
        print('C',i,gap.str(15))
    stop=60
    for a,b,m,d,k,q in radii:
        check(a==stop and b>a)
        stop=b
        l,g,y=A(a)/1000,A(b)/1000,A(d)/10**k
        check(d*10**15>=6*10**k and d*1000<=10**k)
        x=1-g
        B=(pi+2)*A(63)*y/(20*l.sqrt())
        if m>0:
            beta=A(q)/10**5
            check(m*B<1 and (pi+2*g)*((m*B).log()*l).exp()<x*beta)
            E=g*(A(329)-102*x)/100
            u=(E*(1+(1-l)/m)).sqrt()
            check(u+beta*(1-l)<4)
            err=E/m+beta*(2*u+(1-l)*beta)
        else:
            t=A(q)/1000
            check(a+q>=1000 and a>q and B<1)
            err=g**2*pi*(pi+2*t)*(B.log()*t).exp()/(t*(l-t))
        gap=102*(1+l)/100-err-y*y*(120*l+25)/(x*l)
        check(gap>A(1)/200)
        print('R',a,b,gap.str(14))
    check(stop==963)
    fine_grid()
if __name__=='__main__':run()
