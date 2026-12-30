"""Arb checks of the local lifting hypotheses. Exact identities follow from stationarity as proved in the notes."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'locality'))
import mix as m
from mix import R,M,eye,kron,tr,cut,sum0,root,slacks,ip,product
if not __debug__:raise RuntimeError('Run with assertions')
def gap(G,epsilon):
 n=G.nrows()
 for i,j in product(range(n),repeat=2):
  assert (G[i,j]-G[j,i]).contains(0)
 root.pd(G-eye(n)*R(epsilon))
def groups(center):
 P,Q,S,T,G,B,L=center
 n=S.nrows();I=eye(n)
 return [[P+[I-P[0]-P[1]],Q+[I-Q[0]-Q[1]]],[[I-b,b]for b in B]]
def comm(A,B,same):
 n=A[0][0].nrows();q=B[0][0].nrows()
 K=M(n*q,n*q)
 for G,H in zip(A,B,strict=True):
  for a,b in zip(G,H,strict=True):
   E=kron(a,eye(q))-kron(eye(n),b)
   K+=E.transpose()*E
 gap(cut(K,range(int(same),n*q)),'1e-9')
