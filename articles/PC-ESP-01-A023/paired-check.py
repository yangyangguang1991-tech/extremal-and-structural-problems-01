"""Paired zeros and shifted trial integrals. Pure Python 3.10+ with integer and rational bounds."""
import runpy,math
from pathlib import Path
from fractions import Fraction as F
from math import factorial
if not __debug__:
    raise RuntimeError("Enable assertions.")
g=runpy.run_path(str(Path(__file__).with_name('green-check.py')))
S,points,Q,lo,hi=[g[k] for k in ('S','points','Q','pi_lo','pi_hi')]
one=F(1)
bands=[(F(l,100),F(u,100),F(c,10000)) for l,u,c in
       [(94,100,551),(100,104,594),(104,106,622)]]
mv=runpy.run_path(str(Path(__file__).with_name('moving-check.py')))
radial=mv['radial']
A=10**6
U=40000*A
def up(v):
    return (v*A).__ceil__()

def charge(j,d,M,w):
    # Radius j/200, k/p <= M/A. The argument w/A is an average of 1/|z|^2.
    n=min(500,141*j//100)
    t=0
    for i in range(1,n+1):
        if not d[i]:
            continue
        h=w*(i-1)**2
        z=(U*A+4*M*M*i*i)*j*j-(2*j*j-i*i)*A*h
        assert z>0
        t+=d[i]*(U+h)*A*j*j//z
    return F(t,100*S)/hi,F(t+n,100*S)/hi

def cell(l,P,cap,L,H,d,s0):
    e=H*H
    q=Q(L)
    paired=l>=1
    assert P<=1 or paired
    # Start with a one-zero test before any use of the slope.
    assert q+l*F(d[260],2*S)>cap
    def enlarge(j,c,b):
        for m in range(500,max(j,259),-2):
            v=F(d[m],S)
            loss=F(m,100)*v/lo if j else 0
            if (not paired or H*m<200*(3*l-e)) and c>=loss and q+b*L*(c-loss)+l*v/(1 if paired else 2)>cap:
                return m
        return j
    j=enlarge(0,0,0)
    assert j>=260,(l,H,j)
    K=F(0)
    M=up(H/(3*l-e))
    assert 0<M<=A//2
    Cinf=1+F('4.26')*(F(s0,S)-1)-H
    for it in range(6):
        R=F(j,200)
        T=e/R**2
        def valid(x):
            h=cap+x*e/2+(T+F('.021'))*e/12
            b=F('.57095')*(1-h+h*h/2-h**3/6)
            assert 0<h<1 and 0<b<1
            v=(1-x*L)/2
            return one/3-e/45>x+v*v-max(0,b-v)**2+(0 if paired else e**2*((one/3+x)/R)**2/4)
        a,b=750,1501
        while b>a+1:
            k=(a+b)//2
            if valid(F(k,10000)):
                a=k
            else:
                b=k
        assert valid(F(a,10000))
        K=max(K,F(a,10000))
        c0,c1=charge(j,d,M,0)
        C=min(c0,Cinf)
        assert C>0
        excess=q+K*L*C-cap
        if excess>0:
            return 'Green',excess
        if it==5:
            break
        j=enlarge(j,C,K)
        M=min(M,up((cap-q)/(C*l)))
    W=T
    if L and c1<=Cinf:
        a,b=0,up(1/R**2)
        for _ in range(12):
            z=(a+b)//2
            if not z or F(z,A)>1/R**2:
                break
            v,_=charge(j,d,M,z)
            if q+K*L*v>cap:
                b=z
                W=min(W,e*F(z,A))
            else:
                a=z
    D=l/(3*l-e)
    if L:
        D=min(D,(cap-q)/(L*C))
    assert D>=K
    ell=one/3-L*L/45+2*e*e/945
    for _ in range(4 if paired else 0):
        T=min(T,max(e*(F(M,A)**2),e/(2*l)*((1+T+K*e/l)*ell-K)))
    W=min(W,T)
    c=F('.43' if paired else '.35')
    r=2*c*(1+math.isqrt((T*A*A).__floor__()))/A
    s2=min(r*r/3,2*(2*c*H*M/A)**2/3)
    angle=2*c*e*D/(l*(1-r))
    assert 0<r<1 and angle<1
    ell=one/3-L*L/45+2*e*e/945
    V=(1 if paired else 2)*D*e/l
    J=T-T*T/(3*(1+T+V))
    assert 0<W<=T<1 and 0<J<=T
    def gain(x):
        t=x*e/l
        u=1/(1+W+t+t*t/3)
        f=x*(u/(1+P)-one/2+l*u*u*t/(2*(1+P)**2))
        b=(1+T+t)*ell-x+x*max(0,D*e/l-T/(1+D*e/l))
        if not paired:
            b=(1+T+2*t)*ell-x
        assert b>=0
        cost=c*c/2*(b/(1-r*r)+x*x/l*(1 if paired else 1+r*r)/(1-r*r)**2/(1-angle*angle/2))
        a=c*x/(1+s2+2*c*t)-cost
        tail=c*x/(1+s2+5*c*e*D/l)**2
        assert a>=0,(l,L,x,a)
        debit=(J*(ell-x/(1+W+V))+2*x*W/(1+W)**2)/4
        bonus=F('.21' if paired else '.20')*(c*x*(s2+2*c*K*e/l)/(1+s2+2*c*D*e/l)**2+c*c/2*b*r*r/(1-r*r))
        mom,tm=(1/(P+1)-F('.078'),F('.016')) if paired else (F('.422'),F('.0229'))
        return bonus+f+mom*a+tm*tail-debit+F('.00478')*L*L
    return 'Projection',min(gain(K),gain(D))


def main(n=400):
    mv['moments']()
    z=F('.894')
    assert 5*z*z<4
    assert sum(F('2.9')**j/factorial(j) for j in range(15))>(1+z)/(1-z)
    f=5*z**3/12+z/4-F('1.45')/4
    assert 4/hi*f>F('.20') and F('1.35')*f>F('.21')
    assert F('.9')**100*26**3<1
    # Omit t>5. Its density at p=1 is at most 1.5/t^5.
    assert F('.9')*(F('.0229')-9*F(1,4*5**4))>F('.016')
    assert one/180-F('.85')**2/945>F('.00478')
    assert one/6-F('.11237')>2*F('.85')**2*(one/180+F('2.58')/(4*F('2.63')**4))
    t=F('1.7')
    a=sum(t**j/factorial(j) for j in range(18))
    b=a+2*t**18/factorial(18)
    hardy=F('1.1419')*(1-1/a)*(1+(t/(b-1))**2)
    for (l,P,v),w in zip(bands,[54500,59100,62000]):
        assert F(w,10**6)+(P-l)**2/(8*l*l)<v
        assert sum(v**j/factorial(j) for j in range(9))+2*v**9/factorial(9)<hardy
    ans={t:[] for t in ('Green','Projection')}
    assert n%20==0
    for i in range(17*n//20):
        L,H=F(i,n),F(i+1,n)
        d,s=radial(L,H)
        for l,P,cap in bands:
            k,v=cell(l,P,cap,L,H,d,s)
            ans[k].append((v,L,P))
    for k,a in ans.items():
        for l,P,cap in bands:
            part=[r for r in a if r[-1]==P]
            if not part: continue
            v,L,_=min(part)
            print(k,l,P,len(part),'least margin in billionths',(v*10**9).__floor__(),'at',L)
            assert v>0
    assert sum(map(len,ans.values()))==17*n//20*len(bands)
    print('All paired-zero comparisons passed.')

if __name__=='__main__':
    main()
