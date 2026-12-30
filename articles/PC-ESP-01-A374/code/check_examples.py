import json,itertools,pathlib
P=1013
def rank(rows,H):
 piv={}
 for row in rows:
  r=[v%P for v in row]
  for j in sorted(piv):
   if r[j]:
    z=r[j];r=[(a-z*b)%P for a,b in zip(r,piv[j])]
  j=next((i for i,v in enumerate(r) if v),None)
  if j is not None:
   u=pow(r[j],-1,P);piv[j]=[(a*u)%P for a in r]
 return len(piv)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
for path in sorted((pathlib.Path(__file__).parent/'data').glob("example*.json")):
 d=json.loads(path.read_text());arity=d["Bob_arities"];S=d["slack_tables"];base=d["coefficient_base"];incs=d["coefficient_increment_by_Bob_setting_and_nonzero_output"];H=6*(1+sum(k-1 for k in arity))
 def feature(x,b):
  return x+[v*int(k==b[y]) for y,q in enumerate(arity) for k in range(1,q) for v in x]
 rows=[];total=tight=0
 for i,j in itertools.product(range(3),range(4)):
  x=[1,int(i==1),int(i==2),int(j==1),int(j==2),int(j==3)];z=i*4+j
  for b in itertools.product(*(range(k) for k in arity)):
   F=dot(x,base)+sum(dot(x,incs[y][a-1]) for y,a in enumerate(b) if a)
   assert F==sum(S[y][a][z] for y,a in enumerate(b))>=0
   total+=1
   if F==0:tight+=1;rows.append(feature(x,b))
 assert rank(rows,H)==H-1==d["tight_rank"]
 print(path.name,total,tight,H,H-1)
