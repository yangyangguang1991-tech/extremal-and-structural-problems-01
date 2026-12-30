"""Four supporting inequalities and ten local integral couplings."""
from fractions import Fraction as F
from itertools import product
if not __debug__: raise RuntimeError("Enable assertions")
faces=[[0, 0, 2, 0, 1, -3], [0, 0, 3, 2, 1, -4], [0, 1, 3, -1, 1, -4], [1, -4, 4, 0, 0, 0]]
dual=[[0, -1, -1, 0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 1, 0, -1, -1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, -1, -2, -1, 0, 0, 1, 0, 0, -1, 0, 0, 1, -1, 0, 0, -1, 1, 1, -1, -1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, -1, -2, 0, 0, 0, 1, 0, -1, -1, 0, 0, 1, -1, 0, 0, 0, 1, 0, -1, -1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, -1, 1, 1, 0, 1, 0, -1, 0, 0, 1, 0, 0, -1, 0, 0, 1, -1, 0, 0, 0, 1, 0, -1]]
# Validate the dual constraints by evaluating each of 144 deterministic columns per deletion.
for facet,weights in zip(faces,dual,strict=True):
    assert len(weights)==50
    total=[F(t)for t in facet]
    for m,settings in enumerate(((1,2,3,4),(0,1,2,3))):
        w=list(map(F,weights[m*25:(m+1)*25]))
        total[0]+=w[0]
        total[1]+=sum(w[1:5])
        for j,k in enumerate(settings):
            z=w[5+5*j:10+5*j]
            if k==4:
                total[4]+=z[0];total[5]+=sum(z[1:])
            else:
                total[0]+=z[0]/2
                row,col=divmod(k,2)
                a,b=z[1+row],z[2-row]
                c,e=z[3+col],z[4-col]
                total[1]+=a+e
                total[2]+=(c-a)/2
                total[3]+=b-e
        for a,b in product(range(3),repeat=2):
            # The maximum over the 16 choices of four independent bits separates per bit.
            linear=lambda z:(z[a] if a<2 else 0)+(z[2+b] if b<2 else 0)
            assert w[0]+linear(w[1:5])+sum(max(0,w[i]+linear(w[i+1:i+5]))for i in (5,10,15,20))<=0
    assert total[0]>=0 and not any(total[1:])

print("PASS F6 F7 F10 F24, both representative deletions")
V={24:(12,3,0,1,6,2),28:(8,3,1,1,7,3)}
for v in V.values():
 assert all(sum(i*j for i,j in zip(v,row,strict=True))==0 for row in faces)
def table(v):
 scale=2*v[0];_,p,l,r,d,x=[2*u for u in v]
 m=[scale-2*p,p,p]
 obs=[]
 for i,j in product([1,2],repeat=2):
  a=[scale//2-p+l//2-r,0,0]
  b=[scale//2-p-l//2+r,0,0]
  a[i],a[3-i]=p-l//2,r
  b[j],b[3-j]=l//2,p-r
  obs.append((a,b))
 obs.append(([d-2*x,x,x],[d-2*x,x,x]))
 return m,obs
def find(v,drop):
 m,obs=table(v)
 want=[(k,a,b)for k,(a,b)in enumerate(obs)if k!=drop]
 def cap(a,b,c,d):
  M=[[m[0]-2*m[1]+a+b+c+d,m[1]-a-c,m[2]-b-d],[m[1]-a-b,a,b],[m[2]-c-d,c,d]]
  if min(map(min,M))<0:return None
  return M
 def find_joint(M,a,b):
  def one(i,t):
   if i==3:
    if not any(t):return []
    return None
   for x in range(min(t[0],a[i],M[i][0])+1):
    for y in range(min(t[1],a[i]-x,M[i][1])+1):
     z=a[i]-x-y
     if z>min(t[2],M[i][2]):continue
     u=one(i+1,[t[0]-x,t[1]-y,t[2]-z])
     if u!=None:return [[x,y,z]]+u
  return one(0,list(b))
 for a,b,c,d in product(range(m[1]+1),repeat=4):
  M=cap(a,b,c,d)
  if M is None:continue
  out={}
  for k,u,v0 in want:
   J=find_joint(M,u,v0)
   if J is None:break
   assert list(map(sum,J))==u and list(map(sum,zip(*J)))==v0
   assert all(0<=J[i][j]<=M[i][j]for i,j in product(range(3),repeat=2))
   out[k]=J
  if len(out)==4:
   assert list(map(sum,M))==list(map(sum,zip(*M)))==m and sum(m)==2*v[0]
   return M,out
 raise AssertionError('no integer coupling')
for i in (24,28):
 for k in range(5):
  M,T=find(V[i],k)
  print('PASS vertex',i,'deletion',k,'mass',2*V[i][0],M,T)
