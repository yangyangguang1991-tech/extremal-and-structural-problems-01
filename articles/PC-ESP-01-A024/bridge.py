"""Ball enclosures of a primal trial and shifted Fourier kernels.

Python 3.11, python-flint 0.9.0. Keep assertions enabled.
"""
from flint import arb, acb, ctx
from functools import lru_cache

ctx.prec=112
pi=arb.pi()
two=2*pi

def trial(a,b,n,L):
    d=(1000/arb(a)+1000/arb(b)-1)/2
    G=(1+d).gamma()**2
    offsets=[] if a>=1400 else [43,24,17,13,10]
    if a<1300: offsets=[48,27,19,15,12]
    if a<1200: offsets=[53,31,22,17,14]
    zeros=[d+i+1-d*w/500 for i,w in enumerate(offsets)]
    Q=arb(1)
    for i,z in enumerate(zeros):
        Q*=(L*L/z**2-1)/(L*L/(d+i+1)**2-1)
    e=d+len(zeros)
    H=(1+e).gamma()**2
    def val(x,f):
        for z in zeros:f*=1-x*x/(z*z)
        return abs(f).upper()
    p,r=arb(a)/1000,arb(b)/1000
    P=R=arb(0)
    for k in range(n):
        t=arb(k)/n
        f=H/((1+e+t).gamma()*(1+e-t).gamma())
        for j in range(L):
            v=val(t+j,f)
            P+=v**p
            R+=v**r
            f=f*(e-t-j)/(1+e+t+j)
        if k==0:last=val(arb(L),f)
    def end(U,s):
        w=s*(2*d+1)
        assert w>1
        tail=(Q*G/pi)**s*arb(2)**(-s/2)*(L-d)**(-w)*(1+(L-d)/(w-1))
        D=(U+(last**s-1)/2)/n
        return 2*(D+tail)/(1-s*pi*pi/(8*n*n))
    return end(P,p),end(R,r)

def fixed(H):
    cols=[]
    for j in range(H+1):
        for a in ([25,65,160,380,900,2400,6500,20000,70000] if j==0 else [100,600,4000,25000]):
            c=arb(a)/100
            cols+=[[(c,-1,-j,c)],[(c,1,1+j,c)]]
        if j:
            for a in [2,8,70,500]:
                c=arb(a)
                g=-c*(-c).exp()
                cols+=[[(c,1,-j,c),(c,1,1-j,g)],[(c,-1,1+j,c),(c,-1,j,g)]]
    return cols

def terms(Y,co,H):
    assert len(co)==18+16*H
    return [(Y,1,0,arb(1)),(Y,1,1,-(-Y).exp())]+[
        (c,s,j,v*t) for t,col in zip(co,fixed(H)) for c,s,j,v in col]

def base(H,u):
    i=acb(0,u)
    z=(-i).exp()
    ph={j:z**j for j in range(-H,2+H)}
    B=[]
    for col in fixed(H):
        v=acb(0)
        for c,s,j,w in col:v+=w*ph[j]/(c+s*i)
        B.append(v)
    return i,z,B

def bound2(H,u):
    out=[]
    for col in fixed(H):
        v=arb(0)
        for c,s,j,w in col:
            D=1/(c*c+u*u).sqrt()
            l=abs(2*j-1)*arb(1)/2
            v+=abs(w)*D*(l*l+2*l*D+2*D*D)
        out.append(v)
    return out

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

@lru_cache(maxsize=1)
def grid(H,scale):
    Z=[]
    for lo,hi,n,m in [(0,1,512,32),(1,4,160,8),(4,16,80,2),(16,64,32,1)]:
        n=n*scale
        for k in range(lo*n,hi*n):
            u=two*k/n
            M=bound2(H,u) if k%(n//m)==0 else None
            Z.append((base(H,u),M,u,two/n,arb(1)/n))
    return Z,base(H,two*64)

def near(Y,C,H,q1,q2,scale):
    a=(-Y).exp()
    def point(t):
        i,z,B=t
        return abs((1-a*z)/(Y+i)+dot(C,B)).upper()
    def M0(u):
        D=1/(Y*Y+u*u).sqrt()
        v=(1+a)*D*(arb(1)/4+D+2*D*D)
        return v if v<arb(1)/12 else arb(1)/12
    Z,last=grid(H,scale)
    V=[point(r[0]) for r in Z]+[point(last)]
    A=[abs(c) for c in C]
    P=R=arb(0)
    for k,(_,M,u,h,w) in enumerate(Z):
        if M is not None:m=dot(A,M)+M0(u)
        e=m*h*h/8
        v,w1=V[k]+e,V[k+1]+e
        P+=w*(v**q1+w1**q1)
        R+=w*(v**q2+w1**q2)
    return P,R

@lru_cache(maxsize=4)
def roots(H,n):
    z=[acb(0,two*k/n).exp() for k in range(n)]
    return [[z[j*k%n] for j in range(2*H+2)]for k in range(n)]

def far(Y,C,H,q1,q2,scale):
    T=terms(Y,C,H)
    lo=64
    P=R=arb(0)
    while lo<131072:
        length=max(1,lo//(48*min(2,scale)))
        i=acb(0,pi*(2*lo+length))
        u=two*lo
        Z=[acb(0) for _ in range(2*H+2)]
        E=arb(0)
        for c,s,j,w in T:
            Z[H+j]+=w/(c+s*i)
            E+=abs(w)/(c*c+u*u)
        E*=pi*length
        S=sum(abs(z)**2 for z in Z)
        B=S*S
        for k in range(1,len(Z)):
            B+=2*abs(sum(x*y.conjugate() for x,y in zip(Z[k:],Z)))**2
        def wave(q):
            if q<4:
                U=S**((4-q)/2)*B**((q-2)/2)
            else:
                D=int(float(q/2))+1
                if not 2*D>=q:D+=1
                assert 2*D>=q
                count=D*(2*H+1)+1
                U=(sum(abs(dot(Z,ph))**(2*D) for ph in roots(H,count))/count)**(q/(2*D))
            return 2*length*(U**(1/q)+E)**q
        P+=wave(q1)
        R+=wave(q2)
        lo+=length
    b=sum(abs(w) for c,s,j,w in T)/two
    def exterior(q):return 2*lo*(b/lo)**q/(q-1)
    return P+exterior(q1),R+exterior(q2)

def positive(u):
    s=int((u.lower()*10**9).floor().unique_fmpz())
    assert 0<s and u>arb(s-1)/10**9
    return s-1

def assess(row):
    a,b,H,entries=row
    p,r=arb(a)/1000,arb(b)/1000
    scale,n,L=H,256,224
    if a>=1906:scale,n,L=2,384,256
    real=trial(a,b,n,L)
    q1,q2=p/(p-1),r/(r-1)
    assert 2<q2 and q1>q2 and 1<p<r<2
    last=None
    nodes=[]
    links=[]
    for y,*v in entries:
        assert y>0 and len(v)==18+16*H
        Y=two*y/1000
        C=[arb(x)/10**11 for x in v]
        head=near(Y,C,H,q1,q2,scale)
        tail=far(Y,C,H,q1,q2,scale)
        loss=r**3*Y**2*(1/p-1/r)**2/96
        m=[]
        for u,s,x,z in zip((p,r),real,head,tail):
            A=(1-(-u*Y).exp())/(u*Y)
            assert x>0 and z>0 and s>0
            m.append(positive(((A/s).log()-(u-1)*(x+z).log())/u-loss))
        nodes.append(min(m))
        rho=arb(nodes[-1])/10**9
        if last:
            old,t=last
            assert Y>old
            links.append(positive((rho.sqrt()+t.sqrt())**2-r*(Y-old)**2/24))
        last=Y,rho
    print(a,b,H,entries[0][0],entries[-1][0],len(nodes),min(nodes),min(links),flush=True)

def main():
    from pathlib import Path
    import json
    data=json.loads(Path(__file__).with_name('kernels.json').read_text('ascii'))
    assert len(data)==38 and data[0][0]==1060 and data[-1][1]==1963
    assert all(x[1]==y[0] for x,y in zip(data,data[1:]))
    for row in data:
        assert all(type(x)==int for x in row[:3])
        assert all(type(x)==int for r in row[3] for x in r)
        assess(row)
    n=sum(len(r[3]) for r in data)
    assert n==230
    print('Exponent intervals',len(data),'nodes',n,'height intervals',n-len(data))

if __name__=='__main__':
    main()
