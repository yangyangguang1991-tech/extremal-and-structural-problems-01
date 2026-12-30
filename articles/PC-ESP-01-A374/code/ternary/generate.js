'use strict';
// Stable across system languages and ICU versions.
function ordinal(a,b){ return a<b ? -1 : a>b ? 1 : 0; }
const fs=require('fs'),assert=require('assert/strict');
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let c=a%b;a=b;b=c}return a}
function prim(a,orient=false){let g=a.reduce(gcd,0);if(!g)return a.slice();let b=a.map(x=>x/g);if(orient&&b.find(x=>x)<0)b=b.map(x=>-x);return b}
function comb(n,k,fn,a=[],i=0){if(k===0){fn(a);return}for(let j=i;j<=n-k;j++)comb(n,k-1,fn,[...a,j],j+1)}
function det(A){if(!A.length)return 1;if(A.length===1)return A[0][0];return A[0].reduce((s,x,j)=>s+(j%2?-1:1)*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0)}
function rank(A){if(!A.length)return 0;let B=A.map(r=>r.map(BigInt)),n=B[0].length,k=0;function gc(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let c=a%b;a=b;b=c}return a}
 for(let j=0;j<n;j++){let z=B.findIndex((r,i)=>i>=k&&r[j]);if(z<0)continue;[B[k],B[z]]=[B[z],B[k]];for(let i=k+1;i<B.length;i++)if(B[i][j]){let x=B[i][j],y=B[k][j];B[i]=B[i].map((v,l)=>y*v-x*B[k][l]);let g=B[i].reduce(gc,0n);if(g>1n)B[i]=B[i].map(v=>v/g)}k++}return k}
function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0)}
function tr(A){return A[0].map((_,j)=>A.map(r=>r[j]))}
function null1(A){let n=A[0].length;assert.equal(A.length,n-1);return prim(Array.from({length:n},(_,j)=>(j%2?-1:1)*det(A.map(r=>r.filter((_,k)=>k!==j)))))}
const phi=Array.from({length:9},(_,i)=>[1,+(Math.floor(i/3)===1),+(Math.floor(i/3)===2),+(i%3===1),+(i%3===2)]);
const G=Array.from({length:4},(_,u)=>{let i=1+Math.floor(u/2),j=1+u%2;return Array.from({length:9},(_,v)=>+(v===3*i+j)-+(v===3*i)-+(v===j)+ +(v===0))});
const cols=tr(G),Q=[4,5,7,8];
const basis=[];
comb(9,4,S=>{let A=G.map(r=>S.map(i=>r[i])),d=det(A);if(!d)return;assert.equal(Math.abs(d),1);let inv=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>(i+j)%2?-det(A.filter((_,k)=>k!==j).map(r=>r.filter((_,k)=>k!==i)))/d:det(A.filter((_,k)=>k!==j).map(r=>r.filter((_,k)=>k!==i)))/d));basis.push({S,inv})});
const H=new Map;
comb(9,3,S=>{let p=prim(null1(S.map(i=>cols[i])),true);if(p.some(x=>x))H.set(p.join(','),p)});let hp=[...H.values()],candidate=new Map;
comb(hp.length,3,S=>{let v=null1(S.map(i=>hp[i]));if(v.some(x=>x)){for(let s of [1,-1]){let r=v.map(x=>s*x);candidate.set(r.join(','),r)}}});
const cache=new Map;
function fibre(r){let key=r.join(',');if(cache.has(key))return cache.get(key);let Z=new Map;
 for(let {S,inv} of basis){let v=inv.map(a=>dot(a,r));if(v.some(x=>x<0))continue;let z=Array(9).fill(0);S.forEach((j,i)=>z[j]=v[i]);Z.set(z.join(','),z)}
 let h=Array(9).fill(0);Q.forEach((i,j)=>h[i]=r[j]);let z=[...Z.values()],planes=z.map(a=>h.map((x,i)=>x-a[i]));let cells=z.map(a=>a.reduce((s,x,i)=>s|(x===0?1<<i:0),0));let constraints=[];
 for(let a of z)for(let p of hp)if(a.every((x,i)=>x===0||dot(p,cols[i])===0))constraints.push(p);
 let dim=4-rank(constraints);let ans={r,planes,cells,dim};cache.set(key,ans);return ans}
let rays,circ;
if(require.main===module){
rays=[...candidate.values()].filter(r=>fibre(r).dim===1).sort((a,b)=>ordinal(a.join(','),b.join(',')));
console.log('Gale bases',basis.length,'hyperplanes',hp.length,'candidate rays',candidate.size,'fan rays',rays.length);
fs.writeFileSync('rays.json',JSON.stringify(rays.map(r=>fibre(r))));
circ=[];
for(let m=2;m<=5;m++){comb(rays.length,m,S=>{let A=tr(S.map(i=>rays[i])),w=null;comb(4,m-1,I=>{if(w)return;let B=I.map(i=>A[i]);let v=null1(B);if(v.some(x=>x))w=v});if(!w||w.some(x=>!x)||!(w.every(x=>x>0)||w.every(x=>x<0)))return;if(w[0]<0)w=w.map(x=>-x);if(A.some(r=>dot(r,w)!==0))return;circ.push({S,w})});console.log('circuits size',m,circ.filter(c=>c.S.length===m).length)}
fs.writeFileSync('circuits.json',JSON.stringify(circ));
 }else{rays=require('./rays.json').map(r=>r.r);circ=require('./circuits.json')}
module.exports={gcd,prim,comb,det,rank,dot,tr,phi,G,Q,rays,circ,fibre};
