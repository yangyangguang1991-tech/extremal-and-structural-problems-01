"""Reconstruct the small Gram matrices by tracing one site at a time."""
from math import comb
from fractions import Fraction as F
def det(v):
    a,b,c,d,e=v[:5]
    return a*c*e+2*b*c*d-a*d*d-c**3-e*b*b
for n,a,b,c in [(12,15,1,15),(13,147,4,12),(14,784,9,9),(15,441,1,1)]:
    diag=[{1:a,6:b,11:c}.get(i,0) for i in range(n+1)]
    coeff=[(int(i==1),int(i==6)) for i in range(n-4)]
    while len(diag)>7:
        diag=[u+v for u,v in zip(diag,diag[1:])]
    q=[u+v for u,v in zip(diag,diag[1:])]
    while len(coeff)>1:
        coeff=[(i+k,j+l) for (i,j),(k,l) in zip(coeff,coeff[1:])]
    u,v=coeff[0]
    assert a*u*u==c*v*v
    tests=[w[0]*w[2]-w[1]**2 for w in (q,q[1:])]+[det(q),det(q[1:])]
    assert min(tests)>0 and det(diag)<0
    print(n,sum(comb(5,j)*v for j,v in enumerate(q)),q,tests,det(diag))
for h in range(11,20):
    B=comb(h,4)+h
    C=comb(h,3)+comb(h,2)
    assert 4*(h-1)*B==(h*h-7*h+18)*C
    D=comb(h-1,3)+h-1
    E=comb(h-1,2)
    assert 12*(h-2)*(h-1)*(D*C-E*(B+C))==E*C*(h**3-9*h*h+8*h+36)
print("The two cleared identities agree at nine points and have degree at most eight.")
