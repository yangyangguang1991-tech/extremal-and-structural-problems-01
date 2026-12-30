from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,permutations
from math import gcd
import json,hashlib
from catalogue_independent import parse_plane,rank,plane_key

def readfile(typ,v):return [tuple(map(int,l.split()))for l in open(f'primary-{typ}-v{v}.txt')]
def unpack(key):
 k,T,p=parse_plane(key);v=key[p];n=len(T);p+=1;rows=[tuple(key[p+i*n:p+(i+1)*n])for i in range(v)];assert p+v*n==len(key);return k,T,rows

def modrank(rows,D,p,goal):
 basis={}
 for support in rows:
  z=[0]*D
  for i in support:z[i]=1
  for j in range(D):
   if not z[j]:continue
   if j in basis:
    c=z[j];b=basis[j]
    for k in range(j,D):z[k]=(z[k]-c*b[k])%p
   else:
    c=pow(z[j],-1,p);z=[x*c%p for x in z];basis[j]=z;break
  if len(basis)==goal:return len(basis)
 return len(basis)

def verify_record(K,v):
 k,T,Z=unpack(K);n=len(T);r=[len(t)-1 for t in T];s=sum(r);W=sum(t[-1]for t in T);assert len(Z)==v and n>=2 and s<=v and 0<k<W and Z==sorted(Z);assert all(t[0]==0 and all(a<b for a,b in zip(t,t[1:]))for t in T)
 g=k
 for t in T:
  for x in t:g=gcd(g,x)
 assert g==1
 C=[];maxgap=0
 for z in Z:
  assert sum(z)==k and all(0<=x<=t[-1]for x,t in zip(z,T));q=sum(x not in t for x,t in zip(z,T));assert q<=1;maxgap=max(maxgap,q)
  if q==0:C.append((-1,*sum((tuple(int(x==a)for a in t[1:])for x,t in zip(z,T)),())))
 assert rank(C)==s
 # independently canonicalize through all Bob permutations, both U flips, sorted label multiset
 candidates=[]
 for flip in (0,1):
  t=tuple(tuple(a[-1]-x for x in reversed(a))if flip else a for a in T);z=[tuple(a[-1]-x for x,a in zip(x,T)) if flip else x for x in Z]
  for q in permutations(range(n)):
   t2=tuple(t[i]for i in q);key=plane_key(W-k if flip else k,t2)
   if key>K[:len(key)]:continue
   y=sorted(tuple(a[i]for i in q)for a in z);candidates.append((*key,v,*sum(y,())))
 assert K==min(candidates)
 # literal deterministic scores and full affine evaluation tensors, all rows.
 def score(u,j,t):return sum(max(0,a-b)for a,b in zip(Z[j],t))+u*(sum(t)-k)
 A=[(0,0),(1,0)]+[(0,j)for j in range(1,v)];B=[(0,)*n];ids={};pos=1
 for i,t in enumerate(T):
  for x in t[1:]:b=[0]*n;b[i]=x;B.append(tuple(b));ids[i,x]=pos;pos+=1
 D=(v+1)*(s+1);base=score(0,0,B[0]);C0=[0]*D
 for a,(u,j) in enumerate(A):
  for b,t in enumerate(B):
   if a==0 or b==0:C0[a*(s+1)+b]=score(u,j,t) if a==b==0 else score(u,j,t)-base
   else:C0[a*(s+1)+b]=score(u,j,t)-score(u,j,B[0])-score(0,0,t)+base
 g=0
 for x in C0:g=gcd(g,x)
 assert g==1 and any(C0)
 tight=[];words=0
 for u in (0,1):
  for j in range(v):
   ai=[0]+([1]if u else [])+([j+1]if j else [])
   for t in product(*T):
    bi=[0]+[ids[i,x]for i,x in enumerate(t)if x];support=[a*(s+1)+b for a in ai for b in bi];x=score(u,j,t);assert x==sum(C0[c]for c in support)>=0;words+=1
    if x==0:tight.append(support)
 assert modrank(tight,D,1009,D-1)==modrank(tight,D,1013,D-1)==D-1
 # Literal V score equivalence independently from deterministic table on all Bob words
 profiles=[]
 for j in range(v):profiles.append(tuple(score(u,j,t)for u in (0,1)for t in product(*T)))
 assert len(set(profiles))==len(set(Z))
 genuine=len(set(Z))==v;unspl=all(len(t)==2 for t in T)and maxgap==0
 return (tuple(len(t)for t in T),genuine,unspl,words,len(tight),D-1,C0)

def main():
 for f in ['primary-planes.txt','secondary-planes.txt']:assert Path(f).exists()
 assert Path('primary-planes.txt').read_bytes()==Path('secondary-planes.txt').read_bytes()
 totals=Counter();table={};data=[]
 for v in range(2,7):
  for typ in ('genuine','retained'):
   P=Path(f'primary-{typ}-v{v}.txt').read_bytes()
   for j in ('secondary','independent'):assert P==Path(f'{j}-{typ}-v{v}.txt').read_bytes()
  G=set(readfile('genuine',v));R=readfile('retained',v);assert len(set(R))==len(R);stats=defaultdict(lambda:[0,0,0]);counts=Counter();V=set()
  for K in R:
   arity,gen,unspl,words,tight,rk,co=verify_record(K,v);stats[arity][0]+=1;stats[arity][1]+=gen;stats[arity][2]+=gen and unspl
   if gen:V.add(K)
   counts['words']+=words;counts['tight']+=tight;counts['ranks']+=1;counts['maxrank']=max(counts['maxrank'],rk);counts['maxcoeff']=max(counts['maxcoeff'],max(map(abs,co)));counts['genuine_unspl']+=gen and unspl
   data.append({'v':v,'arity':arity,'threshold_key':K,'coeff':co,'tight_rank':rk,'words':words,'tight_words':tight,'genuine':gen})
  assert V==G;table[str(v)]={'genuine':len(G),'retained':len(R),'copies':len(R)-len(G),'stats':{','.join(map(str,a)):b for a,b in sorted(stats.items())},**counts};totals.update({k:counts[k]for k in ['words','tight','ranks']});print('V',v,'genuine',len(G),'retained',len(R),'copy',len(R)-len(G),'literal',dict(counts),'profiles',dict(stats),flush=True)
 assert [table[str(v)]['genuine_unspl'] for v in range(2,7)]==[1,1,3,15,245]
 json.dump(table,open('profile_counts.json','w'),indent=2,sort_keys=True);json.dump(data,open('coefficients.json','w'),separators=(',',':'));print('ALL RECORDS PASS',dict(totals),flush=True)
if __name__=='__main__':main()
