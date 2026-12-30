"""Exact diagnostics for the two product identities and the linear-scale limit."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
def check(b):
    if not b:raise ArithmeticError()
cases=0
for m in range(2,19):
    for a in [0,1,5]:
        vals=[Q((a+3*i*i+7*i)%13-5,4) for i in range(m)]
        vals[0]=1
        L=sum(vals)
        mu=L/m
        U=sum((t-mu)**2 for t in vals)/m
        pairs=list(combinations(range(m),2))
        check(sum((vals[i]-vals[j])**2 for i,j in pairs)==m*m*U)
        for k in range(m+2):
            s=Q(k,m)
            r=[1-s*t for t in vals]
            R=prod(r)
            single=[prod(r[:i]+r[i+1:])for i in range(m)]
            der=-sum(y*v for y,v in zip(vals,single))
            check(der+L*R==-s*sum(y*y*v for y,v in zip(vals,single)))
            dbl=sum((vals[i]-vals[j])**2*prod(r[:i]+r[i+1:j]+r[j+1:]) for i,j in pairs)
            check((1-s*mu)*der-mu*R==-(m+1)*mu*R-s*dbl/m)
            cases+=1
for b in range(2,401):
    d=[Q(1)]
    for j in range(b):d.append(d[-1]*Q(b-j,b))
    c=[d[j-1]-d[j]for j in range(2,b+1)]+[d[-1]]
    check(min(c)>0 and sum(c)==1 and d[0]==d[1])
print('Two identities, point tests including zero factors',cases)
print('Positive consecutive weights, degrees 2 to 400')
