"""Enumerate all supported graph-state labels without elimination."""
from itertools import product,combinations
from collections import Counter
for q,rows in [(3,["001202100","000001212","100122210","201002211","002002201","212220122","122221021","011102200","020112100"]),(4,["030220213","300210001","000133311","221010013","213102322","003020023","203030021","101122200","311323100"])]:
    G=[list(map(int,r)) for r in rows]
    I=range(9)
    assert all(G[i][j]==G[j][i] and G[i][i]==0 for i in I for j in I)
    A=range(q)
    plus=[[((x+y)%3 if q==3 else x^y) for y in A] for x in A]
    times=[[((x*y)%3 if q==3 else 0 if x*y==0 else 1+(x+y-2)%3) for y in A] for x in A]
    neg=[plus[x].index(0) for x in A]
    def total(seq):
        a=0
        for z in seq:a=plus[a][z]
        return a
    def free(S):
        T=sorted(set(I)-set(S))
        labels=[]
        for x in product(A,repeat=len(S)):
            def dot(i):
                return total(times[y][G[i][j]] for j,y in zip(S,x))
            if any(dot(i) for i in T):continue
            labels.append(list(zip(x,map(dot,S))))
        return labels
    for size in (4,5,6):
        count=Counter()
        for S in combinations(I,size):
            L=free(S)
            assert len(L)==q**{4:0,5:1,6:3}[size]
            if size==4:continue
            cuts=list(range(1,1<<(size-1)))
            for x,y in combinations(L,2):
                b=[plus[times[a][d]][neg[times[c][b]]] for (a,b),(c,d) in zip(x,y)]
                assert total(b)==0
                cuts=[D for D in cuts if not total(z for j,z in enumerate(b) if D>>j&1)]
                if not cuts:break
            if size==5:assert len(cuts)==15
            else:assert all(1<t.bit_count()<5 for t in cuts)
            if q==3 and S==(1,2,3,4,5,6):assert cuts==[25]
            count[len(cuts)]+=1
        print(q,size,sorted(count.items()))
        if size==6:assert count==({0:72,1:12} if q==3 else {0:84})

# Exact combinatorial checks for the nine-qubit equality cases.
from itertools import combinations, product
from math import comb,prod
def block(word):
    return ''.join(c*3 for c in word)
def intact(u,v,loss):
    return all(u[j]==v[j] for j in loss)
def test(words):
    assert len(set(words))==len(words)
    assert all(sum(a!=b for a,b in zip(u,v))>=6 for u,v in combinations(words,2))
    counts=[]
    for d in range(1,5):
        counts.append(sum(any(intact(u,v,L) for u,v in combinations(words,2))
                          for L in combinations(range(9),d)))
    return counts
for u in range(4):
    assert test(['0'*9,'0'*u+'1'*(9-u)])==[comb(u,j)for j in range(1,5)]
for m,W in [(3,['100','010','001']),(4,['000','011','101','110'])]:
    # Counts of the three possible splits at sites attaining the bound.
    splits=[[w[i]for w in W]for i in range(3)]
    valid=[f for f in product(range(10),repeat=3)if sum(f)==9 and all(
        sum(h for h,s in zip(f,splits)if s[a]!=s[b])>=6 for a,b in combinations(range(m),2))]
    assert valid==[(3,3,3)]
    received=test(list(map(block,W)))
    assert received==[9,9,3,0]
    print('Rows',m,'split counts',valid,'entangled marginals',received)
def select(s,S):
    return ''.join(s[i]for i in S)
pairs={'000111','111000'}
triples=pairs|{'000000'}
for mask in range(1,32):
    U=[j for j in range(6)if mask>>j&1]
    V=[j for j in range(6)if not mask>>j&1]
    assert all(len({select(a,L)for a in pairs})==2 for L in [U,V])
    X={(select(a,U),select(a,V))for a in triples}
    assert sum((select(x,U),select(y,V))in X for x,y in product(pairs,repeat=2)if x!=y)<=1
    if mask!=7:
        assert any(set(L)&set(U) and set(L)&set(V) for L in [range(3),range(3,6)])
print('Each erased block has 31 cuts and one intact block partition.')
for a in [(1,1,1,1),(1,1,2,2),(1,2,3,6),(1,1,1,2)]:
    number=sum(a[0]*a[j]!=prod(a[i]for i in range(1,4)if i!=j)for j in range(1,4))
    print('Relative moduli',a,'genuine six-qubit marginals',number)
    assert number==[(1,1,1,1),(1,1,2,2),(1,2,3,6),(1,1,1,2)].index(a)
