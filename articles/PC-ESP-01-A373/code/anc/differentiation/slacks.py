"""Join the isolated root to the one-party optimality conditions."""
from jets import *
import jets,root
def extract(Z,r):
 n=len(Z)
 jets.N=n*(n+1)//2
 ind=[(a,b)for a in range(n)for b in range(a+1)]
 U=mat(n,lambda a,b:independent(Z[a][b],ind.index((max(a,b),min(a,b)))))
 A0=tracepos(U,r)
 jets.N=14
 return M(mat(n,lambda a,b:A0.d[ind.index((max(a,b),min(a,b))),0]/(1 if a==b else 2)))
def construct(x,i):
 P,Q,S=arr([x[:4],x[4:5],x[5:8]][i],i)
 L=x[10:]
 _,G,_=form(P,Q,S,L)
 B=[extract(g,k)for g,k in zip(G,ranks[i],strict=True)]
 return list(map(M,P)),list(map(M,Q)),M(S),B
