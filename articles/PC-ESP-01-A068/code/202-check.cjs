'use strict';
// Independent checks of the complex CAR and Hodge identities on five modes.
const assert=require('node:assert/strict');
const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const sq=([a,b])=>a*a+b*b, bar=([a,b])=>[a,-b], zero=[0,0];
const neg=x=>mul(x,[-1,0]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const inner=(x,y)=>x.reduce((s,v,i)=>add(s,mul(bar(v),y[i])),zero);
const V=[0,1,2,3,4],sub=k=>Array.from({length:32},(_,m)=>V.filter(i=>m>>i&1)).filter(v=>v.length===k);
const edges=sub(2),triples=sub(3),faces=sub(4);
const sign=a=>a.reduce((s,v,i)=>a.slice(i+1).reduce((p,w)=>w<v?-p:p,s),1);
const hodge=f=>edges.map(e=>{
 const c=V.filter(i=>!e.includes(i)),j=triples.findIndex(t=>t.join()===c.join());
 return mul(bar(f[j]),[sign([...c,...e]),0]);
});
function contractions(f,basis,smaller){
 return V.map(i=>smaller.map(s=>{
   if(s.includes(i))return zero;
   const p=[i,...s],k=basis.findIndex(y=>y.every(j=>p.includes(j)));
   return mul(f[k],[sign(p),0]);
 }));
}

let seed=198523;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%7-3;};
const scalar=a=>[a,0],vecsum=a=>a.reduce(add,zero);
const norm=a=>inner(a,a)[0];
function create(f,B,P){
 return V.map(i=>P.map(s=>{
   if(!s.includes(i))return zero;
   const j=B.findIndex(u=>u.join()===s.filter(v=>v!==i).join());
   return mul(scalar((-1)**s.indexOf(i)),f[j]);
 }));
}
const basis2=edges.map((e,j)=>edges.map((s,i)=>scalar(+(j===i))));
const basisCon=basis2.map(v=>contractions(v,edges,sub(1)));
let hodgeTests=0,block=0,traceTest=0,tests=0;
for(let n=0;n<55;n++){
 const eta=n<10?[basis2[n],basis2[(n+1)%10]]:Array.from({length:3},()=>edges.map(()=>[rnd(),rnd()]));
 const K=eta.map(e=>contractions(e,edges,sub(1))),F=eta.map(e=>create(e,edges,triples));
 const rho=V.map(i=>V.map(j=>vecsum(K.map(m=>inner(m[j],m[i])))));
 const t=sum(eta.map(norm));
 for(const i in eta)for(const j in eta)for(const a of V)for(const b of V){
   const l=add(inner(F[i][a],F[j][b]),inner(K[i][b],K[j][a]));
   assert.equal(sq(add(l,neg(a===b?inner(eta[i],eta[j]):zero))),0);
   block++;
 }
 const hop=F.flat().map(hodge);
 const outer=(u,i,j)=>vecsum(u.map(v=>mul(v[i],bar(v[j]))));
 let contraction=zero;
 for(let i=0;i<10;i++)for(let j=0;j<10;j++){
   const dG=vecsum(V.map(a=>vecsum(V.map(b=>mul(rho[a][b],inner(basisCon[i][a],basisCon[j][b]))))));
   const lhs=add(outer(hop,i,j),dG),rhs=add(scalar(i===j?t:0),outer(eta,i,j));
   assert.equal(sq(add(lhs,neg(rhs))),0);hodgeTests++;
   contraction=add(contraction,mul(outer(eta,j,i),dG));
 }
 assert.equal(sq(add(contraction,scalar(-sum(rho.map(norm))))),0);
 assert.equal(sum(V.map(i=>rho[i][i][0])),2*t);
 traceTest++;tests++;
}
let grid=0;
for(let j=0;j<=500;j++){
 const D=1000,x=j,E=3*x*(D-x);
 assert(2*E>=3*D*x);
 const q=D/10;
 const large=Math.max(E,2*q*(D-q)-2*q*x-x*x);
 assert(13*large>=2*D*(D-2*x));
 if(j<=50)assert(11*(2*q*(D-q)-2*q*x-x*x)>=18*q*D);
 if(j<=D/16)assert(15*E>=42*x*D);
 else assert(28*(E-3*D*x/2)>=(D-2*x)*2*D);
 grid++;
}
console.log(JSON.stringify({tests,hodgeTests,block,traceTest,grid},null,2));
