from jets import *
start="0.36011963880634 0.16583472259175 0.92192515021276 0.38804951996831 0.41005762317915 0.27382137011509 0.10192447422555 0.93144318473263 0.76462791715273 0.12990585617298 0.02263020458517 0.31030133761413 0.63381605456303 0.14773449447246"
def norm(A):return max(sum(abs(A[i,j]).upper()for j in range(A.ncols())).upper()for i in range(A.nrows()))
def pd(G):
 for i in range(G.nrows()):
  assert G[i,i]>0
  for j in range(i+1,G.nrows()):
   for k in range(i+1,G.nrows()):G[j,k]-=G[j,i]*G[i,k]/G[i,i]
def prove():
 x=[R(v).mid()for v in start.split()]
 for j in range(4):
  obj,fs=Lagrange(x)
  print('iter',j,'support',obj.v.str(30),'grad',norm(obj.d).str(5))
  u=obj.h.solve(obj.d)
  x=[(t-u[i,0]).mid()for i,t in enumerate(x)]
 obj,fs=Lagrange(x)
 Y=obj.h.inv()
 radius=R('1e-44')
 B=[R(t,radius) for t in x]
 F,V=Lagrange(B)
 eta=norm(Y*obj.d)
 a=norm(eye(N)-Y*F.h)
 print('residual correction',eta.str(7),'contraction',a.str(7))
 assert a<R('.01') and eta<radius/2
 assert all(s>0 for s in B)and 1-B[8]-B[9]>0
 assert F.v>R('.1646607649955927223508902611')and F.v<R(1)/6
 print('certified support',F.v.str(60))
 for i,t in enumerate(B):print(i,t.str(52))
 for f,d in zip(V,[(0,4),(4,5),(5,8)]):
  a,b=d
  pd(M([[-f.h[i,j]-(R('0.00001')if i==j else R(0))for j in range(a,b)]for i in range(a,b)]))
  print('local maximum in shape coords. Gradient with respect to the four prices:',[f.d[i,0].str(19)for i in range(10,14)])
 print('PASS isolated real root with positive weights, exact deletion-local score')
 return B,F,V
if __name__=='__main__':prove()
