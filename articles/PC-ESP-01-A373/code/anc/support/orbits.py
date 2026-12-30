"""Signed orbits and the integer coefficient map. Each column indexes one real orbit moment."""
import numpy as np
from pathlib import Path
import sys, json, time, math
import scipy.linalg as la
import scipy.sparse as sp
from itertools import product
from functools import lru_cache
from collections import Counter
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'faces'))
import free
if not __debug__:raise RuntimeError("Run with assertions")
start=time.perf_counter()
def log(*v):print(round(time.perf_counter()-start,3),*v,flush=True)
def action(a,b,i,j,w):
 u=tuple(x^(2*w) for x in a)
 v=tuple(4 if x==4 else ((x%2)*2+x//2 if w else x)^(2*i+j) for x in b)
 s=(-1)**(w*(len(b)-b.count(4))+i*u.count(1)+j*u.count(3))
 return u,v,s
def dataset():
 d=json.loads((here/'core.json').read_bytes())
 assert d['D']==1<<60
 cols=[];X=[]
 for bl,x in d['blocks']:
  u=[]
  for row in bl:
   z={}
   for r,a,b in row:
    assert type(r)==int and r!=0
    assert all(type(k)==int and 0<=k<4 for k in a) and all(type(k)==int and 0<=k<5 for k in b)
    t=(tuple(a),tuple(b));assert t not in z
    z[t]=r
   u.append(z)
  assert len(x)==len(u)and all(len(row)==len(x)and all(type(v)==int for v in row)for row in x)
  assert all(x[i][j]==x[j][i]for i in range(len(u))for j in range(i))
  cols.append(u);X.append(x)
 assert list(map(len,cols))==[79,77,75,75,152]
 return cols,X
def char(row):
 def s(i,j,w):
  d={}; 
  for (a,b),x in row.items():
   u,v,r=action(a,b,i,j,w)
   d[u,v]=r*x
  if d==row:return 1
  if d=={k:-x for k,x in row.items()}:return -1
  return 0
 return (s(1,0,0),s(0,1,0),s(0,0,1))
def matrix(cols):
 keys=set();trips=[];o=0
 for i,bl in enumerate(cols):
  flags={char(row)for row in bl}
  assert flags==[{(1,1,1)},{(1,1,-1)},{(-1,-1,1)},{(-1,-1,-1)},{(1,-1,0)}][i],flags
  n=len(bl)
  for k,r in enumerate(bl):
   for l in range(k+1):
    t=Counter()
    for (a,b),x in r.items():
     for (c,d),y in bl[l].items():
      w,s=free.signed(free.reduceA(a[::-1]+c),free.reduceB(b[::-1]+d))
      if s:t[w]+=s*x*y
    for w,v in t.items():
     if not v:continue
     keys.add(w);trips.append((o+k*n+l,w,v))
     if k!=l:trips.append((o+l*n+k,w,v))
  o+=n*n
 keys=sorted(keys);ix={w:j for j,w in enumerate(keys)}
 i,j,v=zip(*[(r,ix[w],v)for r,w,v in trips])
 A=sp.csr_matrix((np.array(v,dtype=np.int64),(i,j)),shape=(o,len(keys)))
 assert A.nnz==len(trips) and A.shape==(46524,5222),A.shape
 log('orbit map',A.shape,A.nnz,'max column 1-norm',abs(A).sum(axis=0).max(),'max row',abs(A).sum(axis=1).max(),'max entry',max(abs(A.data)))
 return keys,A
