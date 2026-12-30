"""Verify numerical claims from Arancibia's preprint against a local PDF.

Run python check-arancibia.py PATH_TO_PDF with Poppler pdftotext on PATH.
The PDF is not distributed here. The source of the data is Appendix A
and Table 1 of T. Arancibia, https://doi.org/10.26434/chemrxiv.15013683/v1.
The graph checks do not rerun the enumeration in Proposition 7.
"""
from collections import deque
from pathlib import Path
from hashlib import sha256
import re
import subprocess
import sys


def verify(ok, *detail):
    if not ok:
        raise ValueError(detail)


def tau(n, degree, cap):
    left = n-1-degree
    cost = degree
    level = 2
    while left:
        amount = min(cap, left)
        cost += level*amount
        left -= amount
        cap = 3*amount
        level += 1
    return cost


def penalty(n):
    base = tau(n,4,12)
    def t(d,c):
        return tau(n,d,c)-base
    trials = {
        "A1":t(2,6)+2*t(4,10),
        "A2":t(2,4)+2*t(4,8),
        "B1":min(2*t(3,9)+(6-2*j)*t(4,11)+j*t(4,10) for j in range(4)),
        "B2":min(2*t(3,8)+4*t(4,11),2*t(3,6)+t(4,8)+2*t(4,11),2*t(3,4)+2*t(4,8)),
        "C":min(4*t(3,9),t(2,6)+2*t(3,9),2*t(2,6),t(1,3)+t(3,9))}
    least = min(trials.values())
    winners = sorted(key for key in trials if trials[key] == least)
    return base,(n*base+1)//2,least,winners,(n*base+least+1)//2


def decode(n, word):
    verify(5 <= n <= 42 and ord(word[0])-63 == n,n,"header")
    verify(all(63 <= ord(c) <= 126 for c in word), n,"alphabet")
    bits = "".join(format(ord(c)-63,"06b") for c in word[1:])
    count = n*(n-1)//2
    verify(count <= len(bits) < count+6 and '1' not in bits[count:],n,"padding")
    g = [set() for _ in range(n)]
    pos = 0
    for j in range(1,n):
        for i in range(j):
            if bits[pos] == "1":
                g[i].add(j)
                g[j].add(i)
            pos += 1
    verify(all(len(v)==4 for v in g),n,"degree")
    return g


def invariants(g):
    n = len(g)
    W = diameter = 0
    girth = n+1
    for u in range(n):
        dist = [-1]*n
        parent = [-1]*n
        dist[u] = 0
        q = deque([u])
        while q:
            x = q.popleft()
            for y in g[x]:
                if dist[y] < 0:
                    dist[y] = dist[x]+1
                    parent[y] = x
                    q.append(y)
                elif parent[x] != y and parent[y] != x:
                    girth = min(girth,dist[x]+dist[y]+1)
        verify(min(dist) == 0,n,"connectivity")
        W += sum(dist[:u])
        diameter = max(diameter,max(dist))
    return W, diameter, girth


def check(data):
    pages = data.split('\f')
    words = {}
    for page in pages[8:10]:
        for line in page.splitlines():
            line = line.strip()
            m = re.fullmatch(r"n=(\d+):\s*(\S+)", line)
            if m:
                key = int(m[1])
                verify(key not in words,key)
                words[key] = m[2]
            elif words and re.fullmatch(r"[?-~]+",line):
                words[key] += line
    rows = {}
    for line in pages[7].splitlines():
        line = re.sub(r'\(248[^)]*\)','',line)
        fields = line.split()
        if len(fields) < 10 or not fields[0].isdigit():
            continue
        n = int(fields[0])
        ranks = list(map(int,fields[1:4]))
        cases = sorted(e.rstrip(',') for e in fields[4:-5])
        rows[n] = ranks+[cases]+list(map(int,fields[-5:]))
    verify(set(rows)==set(words)==set(range(5,43)),len(rows),len(words))
    total = 0
    for n, word in sorted(words.items()):
        W,diam,girth = invariants(decode(n,word))
        t,b,minimum,winners,lower = penalty(n)
        margin = (248 if n==17 else lower)-W
        expect = [t,b,minimum,winners,lower,W,margin,diam,girth]
        verify(rows[n]==expect,n,rows[n],expect)
        verify(margin>0,n,margin)
        total += W
    print("Orders 5 through 42. All 38 graphs, penalty rows and numerical columns agree.")
    print("Sum of the 38 Wiener indices",total)
    print("Order 17 uses the asserted special bound 248. It is not proved by a graph witness.")
    for n in range(73,89):
        t,b,minimum,winners,lower = penalty(n)
        gap = min(41,34+max(0,n-81))
        print(n, "Theorem 5 excess", lower-b, "A076 excess", gap, "binding",",".join(winners))


if __name__ == "__main__":
    if len(sys.argv)!=2:
        raise SystemExit("Supply the ChemRxiv v1 PDF as the single argument.")
    path = Path(sys.argv[1]).resolve()
    print("Input SHA-256",sha256(path.read_bytes()).hexdigest())
    text = subprocess.run(["pdftotext","-layout","-enc","UTF-8",str(path),"-"],
                          capture_output=True,check=True).stdout.decode("utf8")
    check(text)
