"""Compare the paired-root test with exact interpolation for small odd strengths."""
from math import comb,prod
from itertools import combinations
from moment_certificate import endpoint,certify
import json
from pathlib import Path
nodes=json.loads(Path(__file__).with_name("nodes.json").read_bytes())
checked=alternatives=negatives=tried=0
for n in range(1,23):
    records=[r for r in nodes if r[0]==n and 1<=r[1][0]<=n//2 and r[1]==list(range(r[1][0],n+1))]
    assert len(records)==n//2
    max_k=[certify(*r) for r in records]
    for k in range(1,n+1,2):
        checked+=1
        exact=max([0]+[r[1][0] for r,s in zip(records,max_k) if s>=k])
        a=endpoint(n,k,False)
        lower=endpoint(n,k,True)
        assert lower<=exact<=a<=lower+1
        if a==lower or k==1 or n<=k+1:
            assert exact==a
            continue
        alternatives+=1
        d=k//2
        feasible=True
        for spaces in combinations(range(a+1,n-a-d+1),d):
            tried+=1
            roots=[u+j for j,u in enumerate(spaces)]
            assert roots[-1]+1<=n-a
            value=sum(comb(n,x)*(x-a)*prod((x-r)*(x-r-1) for r in roots) for x in range(n+1))
            if value<0:
                negatives+=1
                feasible=False
                break
        assert exact==a-int(not feasible)
print(json.dumps(dict(checked=checked,distinct_floors=alternatives,negative=negatives,polynomials=tried),sort_keys=True))
