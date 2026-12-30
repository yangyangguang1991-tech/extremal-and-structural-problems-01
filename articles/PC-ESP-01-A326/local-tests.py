"""Independent finite checks for A326. Python 3.10 or later, standard library."""
from collections import Counter
from csv import reader
from hashlib import sha256
from io import StringIO
import json
from math import gcd, lcm, isqrt
from pathlib import Path
from zipfile import ZipFile

def ensure(ok, problem):
    if not ok:
        raise ValueError(problem)

def factors(v):
    d = 2
    while d*d <= v:
        if v % d == 0:
            power = 1
            while v % d == 0:
                power *= d
                v //= d
            yield d, power
        d += 1
    if v != 1:
        yield v, v

def totient(v):
    a = v
    for d, _ in factors(v):
        a = a//d*(d-1)
    return a

def parameters(table):
    count = modular = total = columns = blocks = 0
    for q, record in enumerate(table, 3):
        a, lam, g, n, b, h, prime, root, rank, rows, attempts = map(int, record)
        ensure(q == a and n*2 == totient(q) and rank == n, q)
        e = lcm(*(u//4 if p == 2 and u >= 8 else u-u//p for p, u in factors(q)))
        ensure(e == lam and g == gcd(q,e) and n == b*h, q)
        ensure(b == max(1, totient(g)//2), q)
        total += n
        count += 1
        if b == 1:
            ensure(prime == root == rows == attempts == 0,q)
            continue
        ensure(prime > 1 and all(prime % k for k in range(2,isqrt(prime)+1)), q)
        ensure(attempts == 1 and b <= rows <= totient(e), q)
        r = lcm(q,e)
        ensure(pow(root,r,prime)==1, q)
        ensure(all(pow(root,r//p,prime)!=1 for p,_ in factors(r)), q)
        modular += 1
        columns += n
        blocks += h
    ensure(count == 8190, "number of parameter rows")
    return dict(table=count,modular=modular,total=total,columns=columns,blocks=blocks)

def check_fibers():
    nrows = exponents = matrices = pairs = changed = all_labels = all_tests = 0
    example = None
    for q in range(3,141):
        group = [a for a in range(1,q) if gcd(a,q) == 1]
        m = lcm(q,len(group))
        labels = [a for a in group if 2*a < q]
        U = [s for s in range(1,m) if gcd(s,m) == 1]
        rows = Counter()
        destinations = {n:Counter() for n in labels}
        previous = {}
        r = min(6,len(labels))
        for s in U:
            inv = pow(s,-1,q)
            # Evaluate the original conjugate without factoring off its first term.
            ys = [pow(n*inv%q,s,q) for n in labels]
            ensure(len(set(ys))==len(ys), (q,s))
            x = ys[0]
            rows[x] += 1
            prev = previous.get(s%q)
            if prev and prev[1] != x:
                changed += 1
                if example is None:
                    example = dict(q=q,m=m,first=prev,second=[s,x])
            previous[s%q] = [s,x]
            for n, y in zip(labels,ys):
                destinations[n][y] += 1
        ensure(set(rows) == set(group), q)
        ensure(all(rows[a]*len(group)==len(U) for a in group),q)
        ensure(all(col==rows for col in destinations.values()), q)
        nrows += len(group)
        exponents += len(U)
        matrices += r
        pairs += len(U)*(r*(r-1)//2)
        all_labels += len(labels)
        all_tests += len(labels)*len(U)
    return dict(nrows=nrows,exponents=exponents,matrices=matrices,pairs=pairs,
                changed=changed,example=example), all_labels, all_tests

def run():
    path = Path(__file__).resolve().parent
    code = path / 'code'
    data = reader(StringIO((code/'161B.csv').read_text('utf-8-sig')))
    next(data)
    totals = parameters(data)
    reference = json.loads((code/'161D-audit.cjs.stdout.txt').read_bytes())
    rec, all_labels, all_tests = check_fibers()
    totals.update(rec)
    ensure(totals==reference,'recorded finite counts')
    print(json.dumps(totals,sort_keys=True))
    print(f'All labels checked in {all_labels} matrices and {all_tests} destinations.')
    print('The finite tests do not reconstruct rank pivots.')

if __name__=='__main__':
    run()
