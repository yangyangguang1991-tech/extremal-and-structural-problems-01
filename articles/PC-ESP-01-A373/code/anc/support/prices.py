"""Additional rational deletion witnesses and transversality of the exposed simplex."""
from pathlib import Path
import sys,runpy
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(here.parent/'differentiation'))
import root
from jets import R
def curvature(x):
 f,_=root.Lagrange(x)
 H=f.h.inv()
 K=root.M([[H[10+i,10+j]for j in range(4)]for i in range(4)])
 coeff=[]
 for i in range(4):
  assert K[i,i]>0
  v=R(1)/(2*K[i,i]);u=int(float(v)*10**10)
  assert R(u)/10**10<v<R(u+1)/10**10
  coeff.append(u)
  print('K row',i+1,*[K[i,j].str(15)for j in range(4)],'quadratic coefficient',v.str(20))
 print('PASS quadratic coefficients. Floors times 10^10:',*coeff)
def test(x,V):
 data=runpy.run_path(str(here.parent/'locality'/'deletion.py'))
 faces=data['faces']
 for idx,v,mass in zip(range(4),[(12,3,0,1,10,3),(4,1,0,1,0,0),(4,1,0,0,0,0),(4,0,0,0,0,0)],[Q(1,12),Q(1,2),Q(1,4),Q(1)],strict=True):
  F=[Q(sum(a*b for a,b in zip(v,f,strict=True)),v[0])for f in faces]
  assert F==[mass*int(j==idx)for j in range(4)]
  for k in range(5):
   M,T=data['find'](v,k)
   assert len(T)==4 and k not in T
  print('PASS deletion-local axis witness',idx+1,v,F[idx],flush=True)
 v=[V[0].d[j,0]for j in range(10,14)]
 w=[V[1].d[j,0]for j in range(10,14)]
 assert all(z<0 for z in v[:3]) and v[3]>0 and all(z>0 for z in w[:3]) and w[3]<0
 rho=[-b/a for a,b in zip(v,w,strict=True)]
 assert rho[2]<1<11<rho[3]<12<rho[1]
 print('Ratios -F(second)/F(first)',*[t.str(17)for t in rho])
 for t,s in zip(x[10:],['0.02263020458517181082','0.31030133761413472224','0.63381605456303360910','0.14773449447246363168'],strict=True):
  assert R(s)<t<R(s)+R(1)/10**20
 print('PASS strict separation, all four price enclosures and twenty deletion tests')
if __name__=='__main__':
 x,_,V=root.prove()
 test(x,V)
 curvature(x)
