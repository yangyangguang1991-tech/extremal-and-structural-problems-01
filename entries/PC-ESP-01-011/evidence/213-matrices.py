"""Independent checks using PSD matrices whose entries depend on row XOR column.
Only integer roots and integer sums. The right sides are rounded down.
"""
import json
from random import Random
from itertools import product
base=10**28
def lo43(x):
    v=x**4*base**3
    l=0
    r=1<<((v.bit_length()+2)//3)
    while r>l+1:
        m=(r+l)//2
        if m**3<=v:l=m
        else:r=m
    assert l**3<=v<(l+1)**3
    return l
def power(a):
    # Pair autocorrelation form, separate from the Walsh purity implementation.
    n=len(a)
    s=0
    for x in range(n):
        b=[z*a[i^x] for i,z in enumerate(a)]
        for y in range(n):
            s+=sum(z*b[i^y] for i,z in enumerate(b))**2
    return s
def test(lam):
    n=len(lam)
    h=[abs(sum((-1)**((j&i).bit_count()%2)*z for i,z in enumerate(lam))) for j in range(n)]
    # N_ij=Walsh(lam)_(i xor j) has eigenvalues n*lam.
    s=h[0]
    e=[0]+h[1:]
    D=sum((n*x)**4 for x in lam)-n*s**4
    U2=n*sum(x*x for x in e)
    L=n*sum(x**4 for x in e)
    assert D>=7*L>0
    M=sum(lo43(n*x) for x in lam)
    m=n*(lo43(s)+1)
    assert M>m
    assert U2**4*base**3<=M**3*(D-6*L)
    assert 16*U2**4*base**3<=243*(M-m)**3*D
    c4=14*n**3*s**4*L
    c6=28*n**4*s*s*sum((e[x]*e[y]*e[x^y])**2 for x,y in product(range(n),repeat=2))
    c7=8*n**4*s*sum(e[i]*e[j]*e[k]*e[i^j]*e[i^k]*e[j^k]*e[i^j^k]
                            for i,j,k in product(range(n),repeat=3))
    c8=n**4*power(e)
    assert c6*c6<=28**2*n**3*s**4*U2**4*L
    assert c7**4<=8**4*n**3*s**4*U2**12*L
    assert c8<=U2**4
    excess=c4+c6+c7+c8
    assert excess==n**4*(power(h)-s**8)
    assert excess*base**3<=6*M**3*D
    return (16*U2**4*base**3*10**6)//(243*(M-m)**3*D)
rng=Random(213)
count=0
highest=0
for n in (2,4,8,16,32,64):
    cases=[[1]+[0]*(n-1),[100001,99999]+[100000]*(n-2),list(range(n))]
    for _ in range(9):
        cases.append([rng.randrange(61) for i in range(n)])
    for a in cases:
        if len(set(a))==1:continue
        highest=max(highest,test(a))
        count+=1
assert 999900<=highest<=1000000
print(json.dumps(dict(matrices=count,largestDimension=64,rootDigits=28,ratioMillionths=highest),indent=2))
