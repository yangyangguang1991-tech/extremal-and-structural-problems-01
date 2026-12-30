"""Check the strictly positive zonal expansions of eight squared kernels."""
from fractions import Fraction as Q
def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]
def scale(a,s):
    return [s*x for x in a]
def multiply(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return z
for n,l,N,P in [(5,4,27,[-1,2,8]), (21,4,275,[-1,2,24]),
                (2,5,12,[-1,0,5]), (6,5,56,[-1,0,9]), (22,5,552,[-1,0,25]),
                (7,7,240,[0,-1,0,4]), (22,7,4600,[0,-1,0,9]),
                (23,11,196560,[0,1,0,-20,0,64])]:
    zonal=[[Q(1)],[0,Q(1)]]
    for j in range(1,l):
        zonal.append(add(scale([0]+zonal[j],Q(2*j+n-1,j+n-1)),
                         scale(zonal[j-1],Q(-j,j+n-1))))
    E=multiply(P,P)
    if l%2: E=multiply(E,[1,1])
    E=scale(E,Q(1,sum(E)))
    for j in reversed(range(l+1)):
        c=E[j]/zonal[j][j]
        assert c>0 and sum(zonal[j])==1
        E=add(E,scale(zonal[j],-c))
        if not j: assert c==Q(1,N)
    assert not any(E)
    print('Sphere dimension',n,'strength',l,'mean',c,'all harmonic coefficients positive')
