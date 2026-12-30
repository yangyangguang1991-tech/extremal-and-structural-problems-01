"""Verify the modulus register using only integer arithmetic."""
import csv,json,math
from pathlib import Path
def need(cond):
    if not cond:raise ValueError("invalid record at modulus "+str(q))
def factor(x):
    d=2
    while d*d<=x:
        if x%d==0:
            pp=1
            while x%d==0:pp*=d;x//=d
            yield d,pp
        d+=1
    if x>1:yield x,x
def phi(q):return math.prod(x-x//p for p,x in factor(q))
def exponent(q):return math.lcm(*(x//4 if p==2 and x>=8 else x-x//p for p,x in factor(q)))
seen=set()
single=modular=columns=total=blocks=high=maxp=0
with Path(__file__).with_name("161B.csv").open(encoding="utf-8-sig",newline="") as fh:
    rows=csv.reader(fh)
    header=next(rows)
    if header!="q,lambda,g,N,blocksize,blocks,prime,root,rank,maxrows,attempts".split(","):
        raise ValueError("CSV layout")
    for row in rows:
        q,l,g,n,b,k,p,z,r,h,t=map(int,row)
        need(3<=q<=8192 and q not in seen)
        seen.add(q)
        need(l==exponent(q) and g==math.gcd(q,l))
        need(n==phi(q)//2 and r==n and b==max(1,phi(g)//2) and k*b==n)
        total+=n
        if b==1:
            single+=1
            need(p==z==h==t==0)
            continue
        m=math.lcm(q,l)
        need((p-1)%m==0 and p>2 and list(factor(p))==[(p,p)])
        need(0<z<p and pow(z,m,p)==1 and all(pow(z,m//d,p)!=1 for d,u in factor(m)))
        need(b<=h<=phi(l) and t==1 and p*p+p<2**53-1)
        modular+=1;columns+=n;blocks+=k;high=max(high,b);maxp=max(maxp,p)
need(len(seen)==8190)
need([single,modular,total,columns,blocks,high,maxp]==[5992,2198,10200804,2288780,642754,729,35313601])
print(json.dumps(dict(moduli=len(seen),single=single,modular=modular,odd=total,columns=columns,blocks=blocks,largest_block=high,largest_prime=maxp),sort_keys=True))
