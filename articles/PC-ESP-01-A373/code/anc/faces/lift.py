"""Lift the symmetric deletion prices to all original coordinates and solve for deviations."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import ast,json,sys
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('assertions required')
def getdual():
 raw=ast.parse((here.parent/'locality/deletion.py').read_bytes())
 return next(ast.literal_eval(v.value)for v in raw.body if isinstance(v,ast.Assign) and getattr(v.targets[0],'id','')=='dual')
def twirlrow(w):
 R=[]
 for swap,i,j in product(range(2),repeat=3):
  perm=[0]+[1+2*(k^swap)+(h^(j if k else i))for k in range(2)for h in range(2)]
  base=[w[q]for q in perm]
  row=base.copy()
  for a,b in product(range(2),repeat=2):
   k=(2*(b^j)+(a^i))if swap else(2*(a^i)+(b^j))
   v=[w[5+5*k+q]for q in perm]
   if swap:
    row.extend(x-y for x,y in zip(base,v))
   else:row.extend(v)
  row.extend(w[25+q]for q in perm)
  R.append(row)
 return R
def observations(w):
 unit,A,B,C,D=w[:5]
 p=(A+B+C+D)/4
 s=(A+B-C-D)/4;t=(A-B)/2;u=(C-D)/2
 d,a1,a2,b1,b2=w[-5:]
 ell=sum(w[1+i]-w[6+5*(2*i+j)+i]+w[8+5*(2*i+j)+j]for i,j in product(range(2),repeat=2))/4
 r=sum(w[7+5*(2*i+j)-i]+w[4-j]-w[9+5*(2*i+j)-j]for i,j in product(range(2),repeat=2))/8
 x=(a1+a2+b1+b2)/4;J=4*x-d-4*ell
 F=[2*ell+d-3*x,3*ell+2*r+d-4*x,p+3*ell-r+d-4*x,unit-4*p+4*ell]
 p,l,r,d0,x=3*unit/4-3*J,unit/2-3*J,unit/4-J,2*unit-9*J,unit-5*J
 err=[(A+B+C+D)/4-p,d-d0,a1-x-2*t,a2-x+2*t,b1-x-2*u,b2-x+2*u]
 for i,j in product(range(2),repeat=2):
  k=6+5*(2*i+j);T=t*(-1)**i;U=u*(-1)**j
  err.extend([w[k+i]-w[k+2+j]-(p-l+s-U),w[k+1-i]-(r+s-U),w[k+3-j]-(p-r+T-U)])
 return F,err
def functionals():
 tw=[]
 for ds in getdual():
  group=[]
  for settings,W in zip(((1,2,3,4),(0,1,2,3)),[ds[:25],ds[25:]]):
   if not any(W):continue
   row=[]
   for i in range(30):
    w=[Q(j==i)for j in range(30)]
    col=[]
    for a in twirlrow(w):
     z=a[:5]+[a[5+5*k+j]for k in settings for j in range(5)]
     col.append(-sum(x*y for x,y in zip(W,z,strict=True)))
    row.append(col)
   group+=list(zip(*row))
  tw.append(group)
 E=[]
 for i in range(30):
  f,d=observations([Q(j==i)for j in range(30)])
  assert f==[sum(a[i]for a in g)/8 for g in tw],(i,f,[sum(a[i]for a in g)/8 for g in tw])
  E.append(d)
 return tw,list(zip(*E))
if __name__=='__main__':
 import faces
 normals,fixed=faces.check()
 tw,E=functionals()
 print('group sizes',[len(x)for x in tw])
 L=sum(tw,[])
 print('dual rank',30-len(faces.span(L,30)),'expression rank',30-len(faces.span(E,30)))
 print('dual detects',[i for i,e in enumerate(E)if all(not faces.dot(e,q)for q in faces.span(L,30))])
 assert all(not faces.dot(e,q)for e in E for q in fixed)
 assert all(not faces.dot(e,faces.target(j))for e in E for j in (Q(1,8),Q(1,6)))
