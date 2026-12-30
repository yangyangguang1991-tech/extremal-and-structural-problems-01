"""Two independent finite checks and exact arithmetic for the two witnesses."""
from itertools import combinations_with_replacement
from math import comb, gcd, prod
import json

def require(b):
    if not b:
        raise ArithmeticError("certificate check failed")

def check(x, y):
    require(len(set(x+y)) == 16)
    for j in range(1, 8):
        require(sum(a**j for a in x) == sum(a**j for a in y))
    d = {prod(b-a for a in x) for b in y}
    require(len(d) == 1 and 0 not in d)
    return d.pop()

def expand(a):
    return sorted((1087+s*z)//2 for z in a for s in [-1,1])

a = check(expand([317,541,953,1049]), expand([139,719,827,1087]))
b = check([s*z for z in (5,14,23,24) for s in (-1,1)],
          [s*z for z in (2,16,21,25) for s in (-1,1)])
require((a,b)==(83288438828277883200,1210809600))
g = gcd(a,b)
require(g == 2**6*3**3*5**2*7**2*11*13 == 302702400)
def pp(n, start=1, prefix=()):
    if n == 0:
        yield prefix
    for x in range(start,n+1):
        yield from pp(n-x,x,prefix+(x,))
def moment(x,j):
    return sum(v**j for v in x)

def independent(p):
    # Keys use the seven power sums. Newton identities apply because p>8.
    # A collision between distinct lists would make the constants differ.
    seen=set()
    powers=[tuple(pow(i,j,p) for j in range(1,8)) for i in range(p)]
    for x in combinations_with_replacement(range(p),8):
        key=tuple(sum(c)%p for c in zip(*(powers[i] for i in x)))
        require(key not in seen)
        seen.add(key)
    require(len(seen)==comb(p+7,8))
    return len(seen)
def profiles(p):
    d=p-9
    a=[t for t in pp(8) if max(map(t.count,t))<=d]
    pairs=[(x,y) for x in a for y in a if len(x)+len(y)>=9]
    good=[(x,y) for x,y in pairs if (moment(x,2)+moment(y,2))%p==0]
    cubes={i**3%p for i in range(p)}
    require(len(good)==(0 if p==11 else 2))
    require(all((moment(x,3)-moment(y,3))%p not in cubes for x,y in good))
    if p==13:
        require(len([x for x in a if len(x)>=3])==14)
    return {"ordered_profiles_after_square_test":good,"distinct_keys":independent(p)}
print(json.dumps({"constants":[a,b],"gcd":g,"mod11":profiles(11),"mod13":profiles(13)},indent=2))
