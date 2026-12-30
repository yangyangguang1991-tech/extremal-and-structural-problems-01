"""Use standard Python 3.12. Check the tables and the two exact output streams."""
import json
from pathlib import Path
from math import comb, gcd

def parse(name):
    return [json.loads(s) for s in Path(__file__).with_name(name).read_text('utf-8').splitlines() if s]

def require(ok):
    if not ok: raise ValueError('The certificate does not match the stated counts.')

results=parse('diagonal.txt')
projections=parse('projections.txt')
table=[(15,5,88,11,{1:8,3:6,5:0}),(21,6,24,2,{1:2,3:0,7:0}),
       (14,7,1464,244,{1:154,2:72,7:108}),(18,8,1908,318,{1:112,2:98,3:102,6:156,9:132})]
require(len(results)==len(projections)==len(table))
for r,s,(m,n,N,O,H) in zip(results,projections,table):
    require(r['m']==s['m']==m and r['n']==s['n']==n)
    require(r['levels'][-1]==[0,N] and s['zero']==0 and s['total']==N)
    require(r['histogram']==s['histogram']==[0]+[H[gcd(i,m)] for i in range(1,m)])
    require(sum(s['histogram'])==N==O*sum(gcd(i,m)==1 for i in range(m)))
    w=r['first']
    require(len(w)==n and all(0<=j<m for j in w))
    t=n*(n+1)//(2*m)
    require(t==r['t'])
    F=[0]*m
    for i in range(n):
        for j in range(n-i):
            F[sum(comb(i,k)*w[j+k] for k in range(i+1))%m]+=1
    require(sorted(F)==[t-1]+[t]*(m-2)+[t+1])
    co=[comb(n+1,j+1)-1 for j in range(n)]
    require(co==[sum(comb(l+k,l) for l in range(j+1) for k in range(n-j)) for j in range(n)])
    g=(sum(a*b for a,b in zip(co,w))-t*m*(m-1)//2)%m
    require(g==(F.index(t+1)-F.index(t-1))%m)
    print(m,n,'minimizers',N,'unit orbits',O,'example gap',g)
