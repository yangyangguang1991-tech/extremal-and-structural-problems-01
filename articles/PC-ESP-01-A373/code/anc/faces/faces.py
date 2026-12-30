"""The deletion-local polytope in the original 29 coordinates. Standard library only."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
def span(table,n):
 P=[]
 for row in table:
  row=list(map(Q,row))
  for i,R in P:
   if row[i]:row=[a-row[i]*b for a,b in zip(row,R,strict=True)]
  if not any(row):continue
  i=next(i for i,v in enumerate(row) if v)
  v=[x/row[i]for x in row]
  P=[(k,[x-r[i]*y for x,y in zip(r,v,strict=True)])if r[i]else(k,r)for k,r in P]+[(i,v)]
 piv={i for i,r in P}
 K=[]
 for j in range(n):
  if j in piv:continue
  z=[Q(k==j)for k in range(n)]
  for i,r in P:z[i]=-r[j]
  K.append(z)
 assert len(K)+len(P)==n
 return K
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def target(j):
 p,l,r,d,x=Q(3,4)-3*j,Q(1,2)-3*j,Q(1,4)-j,2-9*j,1-5*j
 row=[1,p,p,p,p]
 for i,k in product(range(2),repeat=2):
  row.extend([Q(1,2)]+[p-l/2 if a==i else r for a in [0,1]]+[l/2 if a==k else p-r for a in [0,1]])
 return row+[d,x,x,x,x]
def check():
 normals=[];allowed=[]
 data=json.loads((here/'active.json').read_bytes())
 assert len(data)==5
 for k,node in enumerate(data):
  ix=[i for i in range(30)if (i//5)!=k+1]
  def select(t):return [t[i] for i in ix]
  cols=[]
  for a,b in product(range(3),repeat=2):
   first=[1,int(a==0),int(a==1),int(b==0),int(b==1)]
   for bits in product(range(2),repeat=4):
    cols.append(first+[q*t for q in bits for t in first])
  ids=list(range(144));mid=select(target(Q(7,48)))
  for q in node['normal']:
   y=list(map(Q,q));assert not dot(y,mid)
   assert all(dot(y,cols[j])>=0 for j in ids)
   ids=[j for j in ids if not dot(y,cols[j])]
  assert ids==node['cols']
  tt=[cols[i]for i in ids]
  wt=list(map(Q,node['weights']));assert min(wt)>0
  assert [dot(wt,g)for g in zip(*tt)]==mid
  face=span(tt,25)
  for f in face:
   assert all(not dot(f,c)for c in tt)
   assert all(not dot(f,select(target(j)))for j in (Q(1,8),Q(1,6)))
   full=[Q(0)]*30
   for i,v in zip(ix,f,strict=True):full[i]=v
   normals.append(full)
  allowed.append(tt)
  print('drop',k,'columns',len(ids),'rank',25-len(face),'strict minimum',min(wt))
 basis=span(normals+[[1]+[0]*29],30)
 print('dimension of intersection face',len(basis),'rank',29-len(basis))
 assert all(not dot(t,q) for t in basis for q in normals)
 names=['1','P1','P2','Q1','Q2']+[t+y for y in ['B11','B12','B21','B22','D'] for t in ['','P1','P2','Q1','Q2']]
 def score(v):
  M=dict(zip(names,v))
  return sum(M[t+'D']for t in names[1:5])-M['D']-sum(M['P'+i]-M['P'+i+'B'+i+j]+M['Q'+j+'B'+i+j]for i,j in product('12',repeat=2))
 assert score(target(Q(7,48)))==Q(7,48)
 fixed=basis and span(normals+[[1]+[0]*29]+[[score([int(t==i)for t in range(30)])for i in range(30)]],30)
 assert len(fixed)==len(basis)-1
 print('dimension at fixed score',len(fixed))
 print('fixed coordinates',[n for i,n in enumerate(names)if not any(q[i]for q in fixed)])
 for z in fixed:print({n:str(t)for n,t in zip(names,z)if t})
 return normals,fixed
if __name__=='__main__':check()
