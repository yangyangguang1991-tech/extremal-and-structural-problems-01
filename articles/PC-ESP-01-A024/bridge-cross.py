"""Second enclosure of the bridge. CPython 3.11 and python-flint 0.9.0.

The integer coefficients are shared. Reconstruct the trial and the kernel,
change the quadrature and recover the tail moments by convolution.
"""
import json
from pathlib import Path
from functools import lru_cache
from flint import ctx, arb, acb
ctx.prec=144
pi=arb.pi()
def Q(n,d):return arb(n)/d
def sq(z):return z.real**2+z.imag**2

def testnorm(a,b):
    n=320 if a<1906 else 448
    L=216 if a<1906 else 288
    t=Q(1000*(a+b)-a*b,2*a*b)
    moves=([53,31,22,17,14] if a<1200 else
           [48,27,19,15,12] if a<1300 else
           [43,24,17,13,10] if a<1400 else [])
    old=[t+j for j in range(1,1+len(moves))]
    new=[o-t*h/500 for o,h in zip(old,moves)]
    assert 0<t<1 and all(0<f<g<L for f,g in zip(new,old))
    p=Q(a,1000)
    r=Q(b,1000)
    tr=(1+t).gamma()**2
    S=R=arb(0)
    for k in range(n):
        x=Q(2*k+1,2*n)
        f=tr*(1+t+x).rgamma()*(1+t-x).rgamma()
        for j in range(L+1):
            v=x+j
            w=f
            for u,z in zip(old,new):
                # Replace a pair of roots in the original quotient.
                assert abs(v-u)>0
                w*=(z-v)*(z+v)*u**2/((u-v)*(u+v)*z**2)
            z=abs(w).upper()
            if k>0 or j<L:
                S+=z**p
                R+=z**r
            else:
                S+=z**p/2
                R+=z**r/2
            f=f*(t-v)/(1+t+v)
            if j==L-1 and k:break
    m=tr/pi
    for u,z in zip(old,new):
        m*=(1+(u*u-z*z)/(L*L-u*u))*(u/z)**2
    def finish(v,s):
        power=2*(t+Q(1,2))*s
        assert power>1
        tail=(m/arb(2).sqrt())**s*(L-t)**(-power)*(1+(L-t)/(power-1))
        return 2*(v/n+tail)/(1-(pi/n)**2/8)**s
    return finish(S,p),finish(R,r)

def blocks(h):
    # One member of each reflected pair. Each term is (frequency, pole,
    # denominator sign, real numerator), using positive exponential signs.
    for j in range(h+1):
        for n in ([25,65,160,380,900,2400,6500,20000,70000] if not j
                  else [100,600,4000,25000]):
            c=Q(n,100)
            yield [(j,c,-1,c)]
        if j:
            for c in map(arb,[2,8,70,500]):
                yield [(j,c,1,c),(j-1,c,1,-c*(-c).exp())]

@lru_cache(maxsize=1)
def samples(H,delta):
    basis=list(blocks(H))
    rows=[]
    for lo,hi,n,m in [(0,1,576,48),(1,3,192,16),(3,12,96,4),(12,60,40,2)]:
        step=pi*2/(n*delta)
        for j in range(lo*n*delta,hi*n*delta):
            u=step*j
            i=acb(0,u)
            phases=[(i*(Q(1,2)+k)).exp() for k in range(H+1)]
            def phase(k):return phases[k] if k>=0 else phases[-k-1].conjugate()
            vals=[sum(w*phase(l)/(c+s*i) for l,c,s,w in col) for col in basis]
            B=None
            if j%(n*delta//m)==0:
                B=[]
                for col in basis:
                    t=arb(0)
                    for l,c,s,w in col:
                        D=(c*c+u*u).sqrt()
                        t+=abs(w)*((abs(2*l+1)*D/2+1)**2+1)/D**3
                    B.append(t)
            rows.append((u,phases[0],vals,B,step))
    rows.append((120*pi,acb(1),[sum(w/acb(c,s*120*pi) for l,c,s,w in col)
                                for col in basis],None,None))
    return rows

def head(Y,C,H,powers,delta):
    grid=samples(H,delta)
    a=[x+y for x,y in zip(C[::2],C[1::2])]
    b=[x-y for x,y in zip(C[::2],C[1::2])]
    t=[abs(x)+abs(y) for x,y in zip(C[::2],C[1::2])]
    def mul(u,v):return sum(m*n for m,n in zip(u,v))
    L=1-(-Y).exp()
    U=2-L
    V=[]
    for u,phase,basis,_,_ in grid:
        f=acb(L*phase.real,U*phase.imag)/acb(Y,u)
        V.append(abs(f+acb(sum(x*z.real for x,z in zip(a,basis)),
                            sum(x*z.imag for x,z in zip(b,basis)))).upper())
    out=[arb(0),arb(0)]
    for k,(u,_,_,B,h) in enumerate(grid[:-1]):
        if B is not None:
            D=(Y**2+u**2).sqrt()
            dp=U*((D/2+1)**2+1)/D**3
            M=mul(t,B)+(dp if dp*12<1 else Q(1,12))
        err=M*h*h/8
        x,y=V[k],V[k+1]
        for j,q in enumerate(powers):
            out[j]+=h*(x**q+y**q+2*((x+err)**q+(y+err)**q))
    return [x/(6*pi) for x in out]

def coefficients(C,H,Y):
    yield 0,Y,1,arb(1)
    yield -1,Y,1,-(-Y).exp()
    for x,y,col in zip(C[::2],C[1::2],blocks(H)):
        for j,c,s,w in col:
            yield j,c,s,x*w
            yield -1-j,c,-s,y*w

def tail(Y,C,H,powers):
    items=list(coefficients(C,H,Y))
    lo=60
    out=[arb(0),arb(0)]
    half=[int(float(q)/2) for q in powers]
    for q,j in zip(powers,half):
        assert 2*j<q<2*j+2 or q.contains(2*j) and 2*j==6
    while lo<150000:
        length=max(lo//87,1)
        u=pi*(2*lo+length)
        Z=[acb(0) for _ in range(2*H+2)]
        penalty=arb(0)
        for j,c,s,w in items:
            Z[j+H+1]+=w/acb(c,s*u)
            # Exact rational difference from midpoint, bounded at left.
            penalty+=abs(w)/((c*c+(2*pi*lo)**2)*(c*c+u**2)).sqrt()
        penalty*=pi*length
        V=Z
        norms=[arb(1),sum(map(sq,Z))]
        for k in range(max(half)):
            W=[acb(0) for _ in range(len(Z)+len(V)-1)]
            for i,y in enumerate(Z):
                for j,x in enumerate(V):W[i+j]+=x*y
            V=W
            norms.append(sum(map(sq,V)))
        for j,(q,k) in enumerate(zip(powers,half)):
            assert norms[k]>0 and norms[k+1]>0
            d=arb(0) if q.contains(6) else q/2-k
            moment=norms[k]**(1-d)*norms[k+1]**d
            out[j]+=2*length*(moment**(1/q)+penalty)**q
        lo+=length
    cap=sum(abs(w) for j,c,s,w in items)/(2*pi*lo)
    return [x+2*lo*cap**q/(q-1) for x,q in zip(out,powers)]

def down(v):
    n=int(float(v)*10**9)-2
    assert n>0 and v>Q(n,10**9)
    return n

def one(a,b,H,rows):
    costs=testnorm(a,b)
    ps=Q(a,1000),Q(b,1000)
    qs=Q(a,a-1000),Q(b,b-1000)
    assert all(q.contains(6)==(c==1200) for q,c in zip(qs,(a,b)))
    delta=max(H,1+(a>=1906))
    radii=[]
    steps=[]
    for y,*v in rows:
        assert len(v)==18+16*H
        C=[Q(n,100000000000) for n in v]
        u=pi*y/500
        main=head(u,C,H,qs,delta)
        ext=tail(u,C,H,qs)
        loss=(u*(b-a)/a)**2*ps[1]/96
        score=[]
        for p,q,J,R,T in zip(ps,qs,costs,main,ext):
            A=((-p*u/2).exp()*(p*u/2).sinh()/(p*u/2))**(1/p)
            B=J**(1/p)*(R+T)**(1/q)
            score.append(down((A/B).log()-loss))
        if radii:
            d=ps[1]*(u-prev)**2/24
            assert u>prev
            x,z=Q(radii[-1],10**9),Q(min(score),10**9)
            steps.append(down(x+z+2*(x*z).sqrt()-d))
        prev=u
        radii.append(min(score))
    print(a,b,H,rows[0][0],rows[-1][0],len(rows),min(radii),min(steps),flush=True)

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('kernels.json').read_text('ascii'))
    assert len(data)==38 and sum(len(row[-1]) for row in data)==230
    lower=1060
    for row in data:
        assert lower==row[0]<row[1]
        one(*row)
        lower=row[1]
    assert lower==1963
    print('Exponent intervals 38 nodes 230 height intervals 192')
