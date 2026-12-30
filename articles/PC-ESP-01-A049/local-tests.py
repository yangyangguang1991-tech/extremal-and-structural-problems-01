"""Gaussian-integer Walsh tests for the flag identity and the shifted reference."""
def times(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sq(a):return times(a,a)
def norm(a):return a[0]**2+a[1]**2
def value(a):
    d=1<<max(a).bit_length()
    total=0
    for h in {x^y for x in a for y in a}:
        row=[(0,0)]*d
        for x,u in a.items():
            if x^h in a:row[x]=times((u[0],-u[1]),a[x^h])
        step=1
        while step<d:
            for i in range(d):
                if i&step:continue
                x,y=row[i],row[i+step]
                row[i]=(x[0]+y[0],x[1]+y[1])
                row[i+step]=(x[0]-y[0],x[1]-y[1])
            step*=2
        total+=sum(norm(z)**2 for z in row)
    assert total%d==0
    return total//d
def real(a):return value({i:(v,0) for i,v in a.items()})
H=100
for Y in [(1,0),(0,1),(3,4)]:
    # Orthogonal columns. The second phase is unrestricted.
    A={(0,0):(15,0),(1,0):(20,0),(0,1):times((-8,0),Y),(1,1):times((6,0),Y)}
    lam=sorted([25,10*(1 if norm(Y)==1 else 5)],reverse=True)
    C=sum(12*norm(z)**2+2*sq(sq(z))[0] for z in A.values())
    P=value({2*i+j:z for (i,j),z in A.items()})
    chi=14*sum(v**4 for v in lam)-C
    assert chi>0
    for R in [1,2,4,8]:
        D=4*R
        w={(2*R+i*R+l)*D+(2*R+j*R+l):z for (i,j),z in A.items() for l in range(R)}
        w[0]=(H,0)
        assert value(w)==H**8+R*H**4*C+R**4*P
        b={l+1:lam[l//R] for l in range(2*R)}
        v={i-1:z for i,z in b.items()}
        L=sum(x*x*y*y*b.get(i^j,0)**2 for i,x in b.items() for j,y in b.items())
        S=sum(x*y*z*b.get(i^j,0)*b.get(i^k,0)*b.get(j^k,0)*b.get(i^j^k,0)
            for i,x in b.items() for j,y in b.items() for k,z in b.items())
        assert real({0:H,**b})==H**8+14*H**4*sum(x**4 for x in b.values())+28*H**2*L+8*H*S+real(b)
        assert real(v)==R**4*real(dict(enumerate(lam)))
        assert 0<=real(v)-real(b)<=16*max(lam)**2*sum(x*x for x in b.values())**3
    print("Phase vector",Y,"chi before scaling",chi)
