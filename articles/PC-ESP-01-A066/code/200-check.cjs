'use strict';
// Gaussian integer checks of the Hodge signs, the six-point fourth moment
// and the two scalar estimates in the five-dimensional lemma.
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
function pf2(psi){
 const A=contractions(psi,edges,sub(1));
 return sum(faces.map(([i,j,k,l])=>sq(add(add(mul(A[i][j],A[k][l]),neg(mul(A[i][k],A[j][l]))),mul(A[i][l],A[j][k])))));
}
let seed=47231;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%7-3;};
let gramEntries=0,moments=0,kernels=0;
const coeff=[[1,0],[-1,0],[0,1],[0,-1]];
const unit=i=>triples.map((_,j)=>[+(i===j),0]);
for(let n=0;n<300;n++){
 const phi=n<100?[unit(n%10),unit(Math.floor(n/10))]:[0,1].map(()=>triples.map(()=>[rnd(),rnd()]));
 const psi=phi.map(hodge),F=phi.map(v=>contractions(v,triples,edges)),A=psi.map(v=>contractions(v,edges,sub(1)));
 let tr2=0;
 for(const a of V)for(const b of V){
   tr2+=sq(add(inner(A[0][a],A[0][b]),inner(A[1][a],A[1][b])));
   for(const i of [0,1])for(const j of [0,1]){
     const lhs=add(inner(F[i][a],F[j][b]),inner(A[j][a],A[i][b]));
     assert.equal(sq(add(lhs,neg(a===b?inner(phi[i],phi[j]):zero))),0);gramEntries++;
   }
 }
 const u=inner(phi[0],phi[0])[0],v=inner(phi[1],phi[1])[0],w=sq(inner(phi[0],phi[1]));
 const lhs=4*sum(psi.map(pf2))+sum(coeff.map(c=>pf2(psi[0].map((x,i)=>add(x,mul(c,psi[1][i]))))));
 const rhs=2*((u+v)**2+u*u+v*v+2*w-tr2);
 assert(Number.isSafeInteger(lhs)&&lhs===rhs);moments++;
 for(const M of A){
   const t=faces.map(([i,j,k,l])=>{
     const r=V.find(x=>![i,j,k,l].includes(x));
     return mul([(-1)**r,0],add(add(mul(M[i][j],M[k][l]),neg(mul(M[i][k],M[j][l]))),mul(M[i][l],M[j][k])));
   }).reverse(); // face masks are in order of decreasing omitted index
   for(const col of M)assert.equal(sq(inner(col.map(bar),t)),0);
   if(inner(t,t)[0]>0)kernels++;
 }
}
let scalarTests=0;
for(let i=0;i<=100;i++){
 const D=1000,q=i;
 assert(4*D*q>=37*q*q);
 assert(96*D*D+12*D*q+75*q*q<100*D*D);
 assert(5*2*q*(D-q)>=9*q*D);
 scalarTests++;
}
console.log(JSON.stringify({gramEntries,moments,nonzeroPfaffianKernels:kernels,scalarTests},null,2));
