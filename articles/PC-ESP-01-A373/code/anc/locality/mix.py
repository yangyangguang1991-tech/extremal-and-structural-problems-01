"""Interval proof of uniform positivity on the coherent transverse slice."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'differentiation'))
from jets import R,M,fields,eye,ctx
import root,slacks
from itertools import product
if not __debug__:raise RuntimeError('assertions required')
def tr(A):return sum(A[i,i] for i in range(A.nrows()))
def ip(A,B):return tr(A.transpose()*B)
def sum0(mats):
 it=iter(mats);z=next(it)
 for a in it:z+=a
 return z
def kron(A,B):
 n=A.nrows();m=B.nrows()
 return M([[A[i,j]*B[u,v] for j in range(n)for v in range(m)]for i in range(n)for u in range(m)])
def cut(A,rows,cols=None):
 if cols is None:cols=rows
 return M([[A[i,j]for j in cols]for i in rows])
def flat(A):return [A[i,j]for i in range(A.nrows())for j in range(A.ncols())]
def stage(src,c):
 P,Q,S,B=src
 n=S.nrows();I=eye(n)
 if c&4:P,Q=Q,P
 if c&2:P=P[::-1]
 if c&1:Q=Q[::-1]
 Y=[]
 for i,j in product(range(2),repeat=2):
  a=i^((c>>1)&1);b=j^(c&1)
  Y.append(I-B[2*b+a]if c&4 else B[2*a+b])
 Y.append(B[4])
 S=S/ip(S,S).sqrt()
 k,p,l,r,d,x=co
 R0=P[0]+P[1];C=Q[0]+Q[1]
 T=k*I+p/4*(R0+C)+l/2*R0+r/4*C
 G=[l/4*(Q[j]-P[i])+r/8*(P[1-i]-Q[1-j])for i,j in product(range(2),repeat=2)]+[d*I+x/4*(R0+C)]
 L=[(p+r)/4*I+x/4*Y[4]+l/4*(Y[j]+Y[2+j])-r/8*(Y[1-j]+Y[3-j]) for j in range(2)]
 assert (ip(S,T*S)+sum(ip(S,g*S*b)for g,b in zip(G,Y))-beta).contains(0)
 return (P,Q,S,T,G,Y,L)
