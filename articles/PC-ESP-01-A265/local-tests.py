"""Sobolev constants from radial beta integrals. Requires python-flint 0.9.0."""
from flint import arb,ctx
ctx.prec=112
def C(n,p):
    r=arb(p)/(p-1)
    a=n/r
    b=n-a
    C0=(arb(n+1)/2).gamma()/((arb(n)/2).gamma()*arb.pi().sqrt())
    mass=C0*a.gamma()*b.gamma()/(r*arb(n).gamma())
    return r**p*a/(b-1)*mass**(arb(p)/n)
for n,p,q,v,l in [(4,3,'1.07136','1.318','5.226'),(5,4,'1.14472','1.966','7.8924')]:
    a=arb(q)
    lower=arb(l)
    assert C(n,p)>lower and (C(n,2)*(n-2)).contains(n)
    if n==4:
        s=(1+(lower/(2*a))**2).sqrt()
        e=a**4+2*a**2*(s+1/(1+s))
    else:
        e=a**5+arb(10)*a**3/3+lower*a
    assert e>2**(n-1) and a**n<arb(v)
    print('Dimension',n,'energy margin in billionths',int(((e-2**(n-1))*10**9).floor().unique_fmpz()),'area below',v)
