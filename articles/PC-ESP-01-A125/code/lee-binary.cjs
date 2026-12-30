// Exact outward interval arithmetic. Common scale B.
const B=10n**36n
const point=x=>[x*B,x*B]
const val=(x,d=1n)=>[x*B/d,(x*B+d-1n)/d]
const add=([x,y],[u,v])=>[x+u,y+v]
const sub=([x,y],[u,v])=>{if(x<v)throw 'negative';return [x-v,y-u]}
const mul=([x,y],[u,v])=>[x*u/B,(y*v+B-1n)/B]
function isqrt(n){
 let l=0n,h=n+1n
 while(h-l>1n){let t=(l+h)/2n;if(t*t<=n)l=t;else h=t}
 return l
}
const rt=([x,y])=>[isqrt(x*B),isqrt(y*B)+1n]
const sq=x=>mul(x,x), cube=x=>mul(sq(x),x)
const half=x=>mul(x,val(1n,2n)),power=x=>mul(x,rt(x))
const m=10n**8n, ix=[0,1,2]
const [X,U,Y,Z,J,H,T,W,C,V]=[462800254n,7166096n,1027060n,3220198n,567412n,30980n,33066n,-61596n,14020n,6931700n]
const S=[[m+U,Z,T],[Z,Y,W],[T,W,H]]
const R=[[U,Z,T],[Z,Y+J,W],[T,W,H+C]]
const prod=(M,N)=>M.map(r=>ix.map(j=>ix.reduce((t,i)=>t+r[i]*N[i][j],0n)))
function det([[a,b,c],[d,e,f],[g,h,i]]){
 return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
}
for(let M of [S,R])if(M[0][0]<=0n||M[0][0]*M[1][1]<=Z*Z||det(M)<=0n)throw 'not SPD'
function roots(M,scale,edges){
 function poly(x){return det(M.map((r,i)=>r.map((a,j)=>a*B-(i===j?x*scale:0n))))}
 return ix.map(i=>{
  let l=edges[i],r=edges[i+1],positive=poly(l)>0n
  if(!poly(l)||!poly(r)||(poly(r)>0n)===positive)throw 'no bracket'
  while(r-l>1n){let y=(r+l)/2n
   if(!poly(y))return [y,y]
   if((poly(y)>0n)===positive)l=y;else r=y
  }
  return [l,r]
 })
}
const A=roots(S,m,[0n,B/1000n,B/10n,2n*B])
const E=roots(prod(S,R),m*m,[0n,B/1000000n,B/1000n,B])
const f=E.map(t=>power(rt(t))).reduce(add),d=A.map(power).reduce(add)
const [x,b,c,v]=[X,J,C,V].map(a=>val(a,m)),one=point(1n)
const ratio=add(power(b),power(c))
let N=power(rt(mul(x,add(x,one)))),D=power(x),h=one
for(let k=1;k<=3;k++){
 N=add(N,mul(h,f));D=add(D,mul(h,d));h=mul(h,ratio)
 let n=add(N,mul(h,power(rt(mul(v,add(v,one))))))
 let q=add(D,mul(h,power(add(v,one))))
 let r=[0n,1036437157669n,1036437167450n,1036437167454n][k]
 let L=val(r,10n**12n),U=val(r+1n,10n**12n)
 if(sq(n)[0]<=mul(cube(L),sq(q))[1]||sq(n)[1]>=mul(cube(U),sq(q))[0])throw 'interval'
 console.log([k,4*2**k-2,String(r),String(r+1n)])
}
