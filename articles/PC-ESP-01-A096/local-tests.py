"""Exact sum supports by multiplicity, number of distinct elements and total."""
from math import comb
def excludes(color,k,s):
    # Limit to target totals inside this same color.
    top=max(color)
    mask=(1<<(top+1))-1
    targets=sum(1<<x for x in color)
    P=[[0]*(s+1) for i in range(k+1)]
    P[0][0]=1
    for v in set(color):
        # add the same value h times, drawing from the earlier support
        for i in range(k-1,-1,-1):
            for j in range(min(s,i)+1):
                x=P[i][j]
                if x:
                    for h in range(1,min(k-i,top//v)+1):
                        P[i+h][min(j+1,s)]|=(x<<(v*h))&mask
    assert not targets&P[k][s]
def combine(*x):
    return [sum(r[i] for r in x if i<len(r))for i in range(max(map(len,x)))]
def check(s):
    C=comb(s,2);D=comb(s-1,2);p=s-1
    h=[0];a=[1];b=C+D-1
    for j in range(1,21):
        assert combine(a,[-z for z in h])==[1+(j-1)*p]+[0]*(j-1)
        H=combine([0]+a,[-z for z in a],h,h,[D])
        A=combine([0]+a,[C],h)
        h,a=H,A
        assert A[-1]==1 and A[-2]==C+j-1
        if j>=3:b+=C+j-2
        if j>=2:assert A[-3]==b
        if j>2:
            x=C+j-2;y=C-s-(j-2)*(p-1)
            assert p*x+(C+j-4)-y>=(p-1)*x
for s in range(3,61):check(s)
for r,k,s in [(3,4,3),(4,4,3),(4,5,3),(4,5,4),(4,6,4)]:
    C=comb(s,2);D=comb(s-1,2)
    a=1;W=[];V=[]
    for j in range(1,r+1):
        U=k*a+C;B=(k-1)*a+D
        V+=[j]*(U-a)+W
        W=W+[j]*B+W
        a=len(V)+1
        assert a-len(W)==1+j*(s-1)
    for i in range(1,r+1):excludes([m+1 for m,v in enumerate(V) if v==i],k,s)
    print('Finite test',r,k,s,len(V))
print('Coefficient checks for 58 values through 20 colors passed.')

# Direct checks of the avoidance criterion
from collections import Counter


def require(condition, context):
    if not condition:
        raise ValueError(context)


def tri(x):
    return x*(x-1)//2


def parameters(r, k, s):
    a, h = 1, 0
    blocks = {}
    for j in range(1, r+1):
        b = (k-1)*a + tri(s-1)
        u = k*a + tri(s)
        blocks[j] = (a, u, h, b)
        a, h = u+h, 2*h+b
    return blocks


def holds(r, k, s, exact):
    p = s-1
    q = min(r-3, p-1 if exact and k > s else k-1)
    return p*q*(2*r-q-3)//2 <= k-1+tri(p)+tri(max(0, p-q))


def color(blocks, x):
    for j in range(len(blocks), 0, -1):
        a, u, h, b = blocks[j]
        if x < a:
            continue
        if x < u:
            return j
        y = x-u
        require(y < h, (x, y))
        for f in range(j-1, 0, -1):
            _, _, w, v = blocks[f]
            if w <= y < w+v:
                return f
            if y >= w+v:
                y -= w+v
    raise ValueError(x)


def failure(r, k, s, exact):
    p = s-1
    b = parameters(r, k, s)
    z = b[1][3]
    top = b[2][0]-1
    levels = []
    cap = min(r-3, p-1 if exact and k > s else k-1)
    for _ in range(cap):
        for i in range(3, r-len(levels)):
            chosen = levels+[i]
            left = k-1-len(chosen)
            count = min(left, max(1, p-len(chosen)))
            terms = [b[j][1]+z-1 for j in chosen]
            terms += [top]*left
            for a in range(count):
                terms[-1-a] -= a
            gap = sum(terms)-sum(b[j][2]+b[j][3] for j in chosen)
            if gap > b[2][3]:
                x = max(0, z+b[2][3]-gap)
                terms.append(b[r][1]+x)
                require(len(terms) == k and min(terms) >= 1, terms)
                require(all(color(b, v) == 1 for v in terms+[sum(terms)]), terms)
                require(len(set(terms)) >= s, terms)
                if exact:
                    require(sorted(Counter(terms).values()) == [1]*p+[k-p], terms)
                return terms
        levels.append(r-1-len(levels))
    raise ArithmeticError((r, k, s, exact))


def exhaustive(r, k, s):
    """Direct sumsets with each possible multiplicity and exact support size."""
    word, full = [], []
    for j in range(1, r+1):
        first = len(full)+1
        full.extend([j]*((k-1)*first+tri(s)))
        full.extend(word)
        word = word+[j]*((k-1)*first+tri(s-1))+word
    bad = [False]*3
    for j in range(1, r+1):
        items = [i for i, c in enumerate(full, 1) if c == j]
        target = sum(1 << i for i in items)
        last = items[-1]
        cutoff = (1 << (last+1))-1
        # (number selected, distinct count, presence of the large multiplicity)
        d = {(0, 0, False): 1}
        for x in items:
            if x+(k-1)*items[0] > last:
                break
            for (a, h, heavy), bits in tuple(d.items()):
                if a == k or h+k-a < s:
                    continue
                for m in range(1, k-a+1):
                    v = (bits << (m*x)) & cutoff
                    if not v:
                        break
                    key = a+m, h+1, heavy or m == k-s+1
                    d[key] = d.get(key, 0) | v
        for (a, h, heavy), bits in d.items():
            if a == k and h >= s and bits & target:
                bad[0] = True
                bad[1] |= h == s
                bad[2] |= h == s and heavy
    expect = [not holds(r, k, s, i > 0) for i in range(3)]
    require(bad == expect, (r, k, s, bad, expect))
    return len(full), tuple(bad)


if __name__ == '__main__':
    examples = 0
    for r in range(3, 19):
        for k in range(3, 31):
            for s in range(3, k+1):
                for exact in (False, True):
                    if not holds(r, k, s, exact):
                        xs = failure(r, k, s, exact)
                        examples += 1
                        if (r, k, s, exact) == (4, 3, 3, True):
                            print('Example', sorted(xs), sum(xs))
    print('Explicit failures', examples)
    totals = Counter()
    for r in range(3, 6):
        for k in range(3, 7):
            for s in range(3, k+1):
                n, bad = exhaustive(r, k, s)
                totals[bad] += 1
                if (r, k, s) == (5, 6, 3):
                    print('Five colors, six terms, three values', n, bad)
    for case, count in sorted(totals.items()):
        print('Violations in the three classes', case, count)
