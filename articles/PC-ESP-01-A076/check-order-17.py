"""Check the order-17 upper bound used in the source note on A076.

The graph6 word is the order-17 entry of Appendix A of Tomas Arancibia,
https://doi.org/10.26434/chemrxiv.15013683/v1 (CC BY 4.0), unchanged.
The distance calculation below is independent of the source software.
"""
from collections import deque

def verify(ok,*detail):
    if not ok:
        raise ValueError(detail)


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


if __name__ == "__main__":
    graph = decode(17, "P[oO?KHCGWCKPC__cRAc??BS")
    W, diameter, girth = invariants(graph)
    verify((W,diameter,girth)==(247,3,3),W,diameter,girth)
    print("Order 17. Connected and four-regular. Wiener index 247, diameter 3, girth 3.")
