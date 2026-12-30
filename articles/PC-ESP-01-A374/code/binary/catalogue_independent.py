from itertools import product,permutations,combinations
from collections import defaultdict,Counter
from math import gcd
import sys

def parse_plane(K):
 n,k=K[:2];p=2;T=[]
 for i in range(n):r=K[p];p+=1;T.append((0,*K[p:p+r]));p+=r
 return k,tuple(T),p

def plane_key(k,T):return (len(T),k,*sum(((len(t)-1,*t[1:])for t in T),()))
def rank(A):
 A=[list(a)for a in A];n=len(A);m=len(A[0])if n else 0;r=0
 for c in range(m):
  z=next((i for i in range(r,n)if A[i][c]),None)
  if z is None:continue
  A[r],A[z]=A[z],A[r]
  for i in range(r+1,n):
   if A[i][c]:
    a,b=A[r][c],A[i][c];g=gcd(a,b);A[i]=[(a//g)*x-(b//g)*y for x,y in zip(A[i],A[r])];h=0
    for x in A[i]:h=gcd(h,x)
    if h:A[i]=[x//h for x in A[i]]
  r+=1
  if r==n:break
 return r

def canon_subsets(s,complete,gap,A,G):
 # complete and gap indices fixed globally, G maps label indices by actual plane symmetries.
 raw={v:set()for v in range(s,7)}
 for c in range(s,min(6,len(complete))+1):
  for C in combinations(complete,c):
   if rank([A[i]for i in C])!=s:continue
   for h in range(7-c):
    for H in combinations(gap,h):raw[c+h].add(tuple(sorted(C+H)))
 out={}
 for v,all0 in raw.items():
  S=set(all0);reps=[]
  while S:
   x=min(S);orbit={tuple(sorted(g[i]for i in x))for g in G};assert orbit<=S;S-=orbit;reps.append(x)
  out[v]=reps
 return out

def generate(path):
 genuine=defaultdict(set);retained=defaultdict(set);stats=Counter();nplanes=0
 for K in [tuple(map(int,line.split()))for line in open(path)]:
  k,T,p=parse_plane(K);assert p==len(K);s=sum(len(t)-1 for t in T);n=len(T);W=sum(t[-1]for t in T)
  C={z for z in product(*T)if sum(z)==k};G=set()
  if s<6:
   for j in range(n):
    for x in product(*(T[i]for i in range(n)if i!=j)):
     b=k-sum(x)
     if 0<b<T[j][-1] and b not in T[j]:G.add(x[:j]+(b,)+x[j:])
  L=sorted(C|G);ids={z:i for i,z in enumerate(L)};complete=tuple(ids[z]for z in sorted(C));gap=tuple(ids[z]for z in sorted(G));A={ids[z]:(-1,*sum((tuple(int(z[i]==a)for a in T[i][1:])for i in range(n)),()))for z in C};assert rank(list(A.values()))==s
  # all actual plane-preserving transformations, independent full permutations
  ops=[]
  for f in (0,1):
   if (W-k if f else k)!=k:continue
   T2=tuple(tuple(a[-1]-x for x in reversed(a))if f else a for a in T)
   for pi in permutations(range(n)):
    if tuple(T2[i]for i in pi)!=T:continue
    map0=tuple(ids[tuple(T[i][-1]-z[i] if f else z[i]for i in pi)]for z in L)
    ops.append(map0)
  assert ops
  ops=sorted(set(ops));reps=canon_subsets(s,complete,gap,A,ops);nplanes+=1
  def key(x):return (*K,len(x),*sum((L[i]for i in x),()))
  for v,xs in reps.items():
   for x in xs:
    genuine[v].add(key(x));stats[(v,'genuine',tuple(len(t)for t in T))]+=1
    for V in range(v,7):
     # add all weak compositions of V-v extra identical rows
     for extra in combinations(range(V-1),v-1):
      b=(-1,*extra,V-1);mult=[b[i+1]-b[i]for i in range(v)]
      y=tuple(i for i,a in zip(x,mult)for _ in range(a));y=min(tuple(sorted(g[i]for i in y))for g in ops);retained[V].add(key(y))
 for v in range(2,7):
  for typ,S in [('genuine',genuine[v]),('retained',retained[v])]:
   with open(f'independent-{typ}-v{v}.txt','w')as f:
    for K in sorted(S):print(*K,file=f,end=' \n')
  print('INDEPENDENT',v,'genuine',len(genuine[v]),'retained',len(retained[v]),flush=True)
 print('PLANES',nplanes,flush=True)
if __name__=='__main__':generate(sys.argv[1]if len(sys.argv)>1 else 'secondary-planes.txt')
