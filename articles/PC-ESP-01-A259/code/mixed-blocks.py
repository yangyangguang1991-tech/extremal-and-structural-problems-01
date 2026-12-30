"""Verify rational block comparisons and separated mixed layouts."""
from itertools import combinations

def check(ok):
    if not ok:
        raise ArithmeticError("block check failed")

def pop(x):
    return bin(x).count("1")

# All length-five words that survive the weight test.
pairs=[]
for x in range(32):
    if pop(x)==4:
        y=x&~(1<<((next(j for j in range(5) if not (x>>j)&1)+1)%5))
        check(pop(y)==3 and pop(x^y)==1)
        pairs.append((x,y))
check(len({i for p in pairs for i in p})==10)
print("Disjoint length-five pairs:",pairs)
for b,m in [(3,1),(4,4),(5,11),(6,32)]:
    a=2**(b+m)-m*2**(m-1)
    check((a**8==224**(b+m)) if b==4 else (a**8>224**(b+m)))
print("Power comparisons and unique equality at (4,4) verified.")
for d in range(24,257):
    q,u=divmod(d,8)
    r=4*q+u
    groups=[([t+k*q for k in range(4)],4) for t in range(q)]
    if u>=4:
        b,m=(4,3) if u==7 else (3,1)
        groups=[([t+k*(q+1) for k in range(4)],4) for t in range(q)]
        groups.append(([q+k*(q+1) for k in range(b)],m))
        r-=m
    used=set()
    count=1
    for sites,m in groups:
        check(all(0<=i<r and i not in used for i in sites))
        used.update(sites)
        check(all(min(j-i,r+i-j)>=3 for i,j in combinations(sites,2)))
        b=len(sites)
        count*=2**(b+m)-m*2**(m-1)
    check(r+sum(m for _,m in groups)==d)
    v=count*2**(r-len(used))-r
    old=224**q*2**u-(4*q+u)
    check(v<old if u>=4 else v==old)
    if d<=31:print(d,r,v)
print("Mixed layouts through dimension 256 verified.")
