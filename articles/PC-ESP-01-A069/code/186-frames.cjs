'use strict';
// Independent exact test: direct Pauli sum vs exterior minors and the sorted formula.
// Only integers are used. Complex pairs below stand for Gaussian integers.
const assert=require('node:assert/strict');
const arr=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const par=x=>(x^(x>>1)^(x>>2)^(x>>3)^(x>>4))&1;
const zeros=n=>new Float64Array(n);
const report={spectra:0,paired:0,rectangular:0,pauliTerms:0,minors:0,exactCB:0,strict:0};
let seed=414173;
const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
function frame(n,layers){
 const re=arr(n,i=>arr(8,k=>+(i===k))),im=arr(n,i=>arr(8,()=>0));
 let scale=1;
 for(let l=0;l<layers;l++){
   const p=arr(n,i=>i);
   for(let i=n-1;i;i--){const j=rnd(i+1);[p[i],p[j]]=[p[j],p[i]];}
   for(let k=0;k<n;k+=2){
     const i=p[k],j=p[k+1],t=(k+l)%3===0;
     for(let z=0;z<8;z++){
       const a=re[i][z],b=im[i][z],c=re[j][z],d=im[j][z];
       re[i][z]=3*a+4*(t?-d:c);im[i][z]=3*b+4*(t?c:d);
       re[j][z]=3*c+4*(t?-b:-a);im[j][z]=3*d+4*(t?a:-b);
     }
   }
   scale*=5;
 }
 for(let i=0;i<8;i++)for(let j=0;j<8;j++){
   let a=0,b=0;
   for(let k=0;k<n;k++){a+=re[k][i]*re[k][j]+im[k][i]*im[k][j];b+=re[k][i]*im[k][j]-im[k][i]*re[k][j];}
   assert.equal(a,i===j?scale**2:0);assert.equal(b,0);
 }
 return {n,re,im,scale};
}
function state(u,v,t){
 const n=u.n,m=v.n, R=zeros(n*m),I=zeros(n*m);
 for(let i=0;i<n;i++)for(let j=0;j<m;j++)for(let k=0;k<8;k++){
   R[i*m+j]+=t[k]*(u.re[i][k]*v.re[j][k]+u.im[i][k]*v.im[j][k]);
   I[i*m+j]+=t[k]*(u.im[i][k]*v.re[j][k]-u.re[i][k]*v.im[j][k]);
 }
 return {n,m,R,I,scale:BigInt(u.scale*v.scale)};
}
function pauli({n,m,R,I,scale}){
 let total=0n;
 // For each pair of shifts, compute all signs by a Walsh transform.
 for(let x=0;x<n;x++)for(let y=0;y<m;y++){
   const a=zeros(n*m),b=zeros(n*m);
   for(let i=0;i<a.length;i++){
     const j=i^(x*m+y);
     a[i]=R[i]*R[j]+I[i]*I[j];b[i]=R[i]*I[j]-I[i]*R[j];
   }
   for(let h=1;h<a.length;h*=2)for(let k=0;k<a.length;k+=2*h)for(let j=k;j<k+h;j++){
     const A=a[j],B=b[j];a[j]+=a[j+h];a[j+h]=A-a[j+h];b[j]+=b[j+h];b[j+h]=B-b[j+h];
   }
   for(let z=0;z<a.length;z++){
     const useI=par((x*m+y)&z)^par(((x*m+y)&z)>>5);
     assert((useI?a[z]:b[z])===0); // Both IEEE signs of zero denote exact integer zero.
     const val=useI?b[z]:a[z];
     assert(Number.isSafeInteger(val)&&Math.abs(val)<=2**40);
     total+=BigInt(val)**4n;
     report.pauliTerms++;
   }
 }
 const d=BigInt(n*m);
 assert.equal(total%d,0n);return total/d;
}
function planes(n){
 const P=[];
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++){
   const d=a^b^c;
   if(d>c)P.push([a,b,c,d]);
 }
 return P;
}
function cb(w){
 const t=w.map(BigInt),sum=r=>t.reduce((s,v)=>s+v**BigInt(r),0n);
 const invariant=7n*sum(4)**2n-6n*sum(8);
 const lin=planes(8).reduce((s,A)=>s+A.reduce((p,i)=>p*t[i]**2n,1n),0n);
 const det=t.reduce((s,v)=>s*v,1n);
 const quad=lin+14n*det;
 return {lin,quad,invariant,bound:invariant+72n*lin+96n*quad};
}
const perms=[];
function gen(p,L){if(!L.length){let s=1;for(let i=0;i<4;i++)for(let j=0;j<i;j++)if(p[i]<p[j])s=-s;perms.push([p,BigInt(s)]);return}
 for(const k of L)gen([...p,k],L.filter(i=>i!==k));}
gen([],[0,1,2,3]);
function determinant(A,B,T){
 let a=0n,b=0n;
 for(const [p,s] of perms){
   let r=s,i=0n;
   for(let j=0;j<4;j++){
     const k=A[j]*T.m+B[p[j]],u=BigInt(T.R[k]),v=BigInt(T.I[k]);
     if(!u&&!v){r=0n;i=0n;break;}
     [r,i]=[r*u-i*v,r*v+i*u];
   }
   a+=r;b+=i;
 }
 report.minors++;return [a,b];
}
function exterior(T,T2){
 const P=planes(T.n),g=new Map();
 for(const A of P){
    const key=A.slice(1).map(i=>i^A[0]).sort((a,b)=>a-b).join(',');
    if(!g.has(key))g.set(key,[]);g.get(key).push(A);
 }
 let lin=0n,quad=0n;
 for(const X of g.values())for(const Y of g.values()){
   let a=0n,b=0n,ar=0n,ai=0n;
   for(const A of X)for(const B of Y){
     const [r,i]=determinant(A,B,T);a+=r;b+=i;
     if(X===Y){const [u,v]=determinant(A,B,T2);ar+=u;ai+=v;}
   }
   quad+=a*a+b*b;
   if(X===Y){assert.equal(ai,0n);lin+=ar*T.scale**4n;}
 }
 return {lin,quad};
}
module.exports={cb,frame,pauli,state,exterior,report};
if(require.main===module){
const spectra=[
 [9,8,8,8,8,8,8,1],[8,8,8,8,8,8,3,1],[9,4,1,1,1,1,1,1],
 [12,12,12,12,12,6,6,1],[12,12,12,12,12,10,2,1],
 [12,12,12,12,12,9,8,2],[13,6,6,3,3,3,3,3],[12,10,6,5,5,5,5,5],
 [8,8,8,8,8,4,4,4],[7,7,7,7,7,7,7,7]
];
for(const w of spectra){
 const L=cb(w);
 report.spectra++;
 for(const [n,layers] of [[8,0],[16,0],[8,2],[16,2]]){
    const u=frame(n,layers),T=state(u,u,w),T2=state(u,u,w.map(i=>i*i));
    const measured=pauli(T),factor=T.scale**8n;
    const {lin,quad}=exterior(T,T2);
    assert(lin<=factor*L.lin&&quad<=factor*L.quad);
    const upper=L.invariant*factor+96n*quad+72n*lin;
    assert(measured<=upper&&upper<=L.bound*factor);
    if(!layers){
       assert.equal(measured,L.bound*factor);assert.equal(lin,L.lin*factor);assert.equal(quad,L.quad*factor);
       report.exactCB++;
    }
    if(measured<L.bound*factor)report.strict++;
    report.paired++;
 }
 for(const [n,m] of [[8,16],[16,32]]){
    const u=frame(n,2),v=frame(m,2),T=state(u,v,w),val=pauli(T);
    assert(val<=L.bound*T.scale**8n);
    report.rectangular++;
    if(val<L.bound*T.scale**8n)report.strict++;
 }
}
const sample=spectra[3];
const num=cb(sample).bound,den=BigInt(sample.reduce((s,x)=>s+x*x,0))**4n;
function gcd(a,b){return !b?a:gcd(b,a%b);}
const g=gcd(num,den);
console.log(JSON.stringify({...report,sample,optimalPurity:(num/g)+'/'+(den/g)},null,2));
}
