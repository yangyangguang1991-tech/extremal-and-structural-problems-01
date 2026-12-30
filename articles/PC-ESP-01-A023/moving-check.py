"""Moving real projections. Pure Python 3.10+ with integer and rational bounds."""
import runpy
from pathlib import Path
from fractions import Fraction as F
from math import factorial
if not __debug__:
    raise RuntimeError("Enable assertions.")
g=runpy.run_path(str(Path(__file__).with_name('green-check.py')))
S,points,Q,lo,hi=[g[k] for k in ('S','points','Q','pi_lo','pi_hi')]
one=F(1)
bands=[(F('.70'),F('.76'),F('.0446')),(F('.76'),F('.80'),F('.0479')),
       (F('.80'),F('.81'),F('.0481')),(F('.81'),F('.82'),F('.0491'))]

def check_cap(l,P,cap,n=1800):
    b=0
    s=0
    w=0
    best=0
    G=10**10
    for j in range(n):
        u,v=F(j,n),F(j+1,n)
        base=2*g['cos_bound'](lo*u/2,8)
        y=g['power_bound'](base,P if base>=1 else l)*(1-g['cos_bound'](P*hi*v/2,7))
        y=(y*G).__ceil__()
        # Numerator of the triangular average at v, scaled by n^2.
        b+=2*s+y
        s+=y
        if 3*j<n:
            best=max(best,F(y,G))
        else:
            best=max(best,F(b,G*j*j))
        for a,d in [(u/2,v/2),(1-v/2,1-u/2)]:
            t=d+F(1,2)
            gap=l*(1/t**2+1/(1+t)**2+1/(2+t))/24
            w+=(y*P/(lo**2*(1+P*a)**2*(1+gap))).__ceil__()
    h=max(best,F(s,G*n))
    cap0=F('.269')-2*l/(hi**2*(1+l))
    assert cap0>0
    x=cap0*h+F(w,G*n)
    top=x-x*x/2+x**3/3
    print('Angular',l,P,'log upper in millionths',(top*10**6).__ceil__())
    assert top<cap,(float(top),float(cap))
    assert sum(cap**j/factorial(j) for j in range(10))+2*cap**10/factorial(10)<F('1.051')

# E min(t,2)^2 and E 2(min(t,5)-2)_+ for the p=1 density.
def moments():
    def t(x):
        z=F(1,1+x*x)
        a=g['square_root'](z)
        return F(x*a,S),F(x*(a+1),S),F(a,S),F(a+1,S)
    a,b,c,d=t(2)
    e,f,i,j=t(5)
    M=F(3,2)*(a**3/3+4*(F(2,3)-b+a**3/3))
    R=3*((c**3-j**3)/3+5*(F(2,3)-f+e**3/3)-2*(F(2,3)-a+b**3/3))
    assert M>F('.422') and R>F('.0229')
    assert F('.174')*F('.420')>F('.073')
    assert F(2,3)-F('.75')**2/45>0

def radial(L,H):
    d,s0=points(L,H)
    for i in range(1,len(d)):
        v=1-F(i,526)**2
        plus=(2-F(s0,S))*F('.073')*(v*v/4-v**3/6)
        # Recover the unclipped difference from the two directed terms.
        s1=g['square_root'](1+(H/F('2.63'))**2)+1
        u,r=g['radial'](i)
        val=g['loglo'](s1+u,s1-u)//2-((2*S-s0)*r+S-1)//S
        d[i]=max(0,val+(plus*S).__floor__())
    return d,s0

def cell(l,P,cap,L,H,d,s0,memory):
    e=H*H
    q=Q(L)
    def enlarge(j,c,b):
        for m in range(500,max(j,259),-2):
            v=F(d[m],S)
            if q+b*L*(c-F(j,400)*v)+l*v/2>cap and c>=F(j,400)*v:
                return m
        return j
    j=enlarge(0,0,0)
    assert j>=260
    K=F(0)
    for it in range(7):
        R=F(j,200)
        a,b=800,1201
        def valid(x):
            return one/3-e/45>x+(1-x*L)**2/4+e**2*((one/3+x)/R)**2/4
        while b>a+1:
            k=(a+b)//2
            if valid(F(k,10000)):
                a=k
            else:
                b=k
        if valid(F(a,10000)):
            K=max(K,F(a,10000))
        assert K>0
        if j not in memory:
            v=sum(d[i]*j*j//(j*j+i*i) for i in range(1,j+1))
            memory[j]=F(v,100*S)/hi
        C=min(memory[j],1+F('4.26')*(F(s0,S)-1)-H)
        assert C>0
        excess=q+K*L*C-cap
        if excess>0:
            return 'Green',excess
        nxt=enlarge(j,C,K)
        if nxt==j or it==6:
            break
        j=nxt
    T=e/R**2
    D=l/(3*l-e)
    if L:
        D=min(D,(cap-q)/(L*C))
    assert D>=K
    c=F('.32')
    r=2*c*H/R
    A=2*c*e*D/(l*(1-r))
    assert 0<r<1 and A<1
    def gain(x):
        t=x*e/l
        u=1/(1+T+t+t*t/3)
        f=x*(u/(1+P)-one/2+l*u*u*t/(2*(1+P)**2))
        b=(1+T+2*t)/3-x
        assert b>=0
        cost=c*c/2*(b/(1-r*r)+x*x/l*(1+r*r)/(1-r*r)**2/(1-A*A/2))
        a=c*x/(1+r*r/3+2*c*t)-cost
        # A uniform denominator keeps the second term linear.
        tail=c*x/(1+r*r/3+5*c*e*D/l)**2
        assert a>=0,(float(x),float(a),float(H))
        return f+F('.422')*a+F('.0229')*tail
    margin=min(gain(K),gain(D))-(T+F('.021'))/12+F('.0049')*L*L
    return 'Projection',margin

def main(n=200):
    moments()
    for b in bands:
        check_cap(*b)
    ans={t:[] for t in ('Green','Projection')}
    for i in range(3*n//4):
        L,H=F(i,n),F(i+1,n)
        d,s=radial(L,H)
        cache={}
        for l,P,cap in bands:
            k,v=cell(l,P,cap,L,H,d,s,cache)
            ans[k].append((v,L,P))
    for k,a in ans.items():
        v,L,P=min(a)
        print(k,len(a),'least margin in billionths',(v*10**9).__floor__(),'at',L,P)
        assert v>0
    assert sum(map(len,ans.values()))==3*n//4*len(bands)
    print('Moving projection comparisons passed.')

if __name__=='__main__':
    main()
