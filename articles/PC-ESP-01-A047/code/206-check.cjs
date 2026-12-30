'use strict';
// Integer checks for 206. No external dependencies. The definitions below are
// shared with 207 (Walsh transform) and 208 (rank 18 example).
const assert=require('node:assert/strict');
const range=n=>Array.from({length:n},(_,i)=>i);
const sum=a=>a.reduce((t,x)=>t+x,0n);
const product=a=>a.reduce((t,x)=>t*x,1n);
const xor=a=>a.reduce((s,x)=>s^x,0);
function walsh(a){
 for(let l=1;l<a.length;l*=2)for(let i=0;i<a.length;i+=l*2)for(let j=i;j<i+l;j++){
  const x=a[j],y=a[j+l];a[j]=x+y;a[j+l]=x-y;
 }
 return a;
}
function direct(a){
 const n=a.length;
 let total=0n;
 for(let h=0;h<n;h++)for(const c of walsh(a.map((x,i)=>x*a[i^h])))total+=c**4n;
 assert.equal(total%BigInt(n),0n);
 return total/BigInt(n);
}
function geometry(n){
 const planes=[],cubes=[],seen=new Set();
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){
   const l=i^j^k;if(l>k)planes.push([i,j,k,l]);
 }
 for(const p of planes)for(let h=1;h<n;h++){
  if(p.includes(p[0]^h))continue;
  const c=[...p,...p.map(i=>i^h)].sort((a,b)=>a-b),key=c.join(',');
  if(!seen.has(key)){seen.add(key);cubes.push(c);}
 }
 return {planes,cubes};
}
function poly(a,G,withGrad=false){
 const n=a.length,grad=a.map(()=>0n);
 let total=0n;
 const term=(coeff,index,e)=>{
   const xs=index.map(i=>a[i]**e),v=coeff*product(xs);total+=v;
   if(withGrad)for(let k=0;k<index.length;k++){
    const i=index[k];grad[i]+=coeff*e*(a[i]**(e-1n))*product(xs.filter((_,j)=>j!==k));
   }
 };
 for(let i=0;i<n;i++){
  term(1n,[i],8n);
  for(let j=0;j<i;j++)term(14n,[i,j],4n);
 }
 for(const p of G.planes)term(168n,p,2n);
 for(const c of G.cubes)term(1344n,c,1n);
 return {total,grad};
}
function compress(a,h){
 const b=a.slice();
 for(let i=0;i<a.length;i++){const j=i^h;if(i<j&&a[i]<a[j])[b[i],b[j]]=[a[j],a[i]];}
 return b;
}
module.exports={sum,product,xor,walsh,direct,geometry,poly,compress,range};
if(require.main===module){
 let seed=38177;
 const rnd=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed>>>8)%n;};
 const result={cubeMultiplicities:[],geometries:[],partitions:0,planeIncidences:0,energyTests:0,compressions:0,strict:0,gradientTests:0};
 // Enumerate all affine maps from F_2^3 onto F_2^k.
 for(let k=0;k<=3;k++){
  const n=1<<k;let count=0;
  for(let x=0;x<n;x++)for(let y=0;y<n;y++)for(let z=0;z<n;z++){
   if(new Set([0,x,y,z,x^y,x^z,y^z,x^y^z]).size===n)count+=n;
  }
  result.cubeMultiplicities.push(count);
 }
 assert.deepEqual(result.cubeMultiplicities,[1,14,168,1344]);
 for(const n of [2,4,8,16,32]){
  const G=geometry(n);
  assert.equal(G.planes.length,n*(n-1)*(n-2)/24);
  assert.equal(G.cubes.length,n*(n-1)*(n-2)*(n-4)/1344||0);
  result.geometries.push({n,planes:G.planes.length,cubes:G.cubes.length});
  // For each ordered i,j the four planes containing i but not j in each
  // incident 3-flat partition the required terms, and the complements pair up.
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
   const incident=G.cubes.filter(c=>c.includes(i)&&c.includes(j)),counts=new Map();
   for(const p of G.planes)if(p.includes(i)&&!p.includes(j)){
    const eight=p.concat(p.map(k=>k^i^j)).sort((a,b)=>a-b);
    const key=eight.join(',');counts.set(key,(counts.get(key)||0)+1);
    const other=eight.filter(k=>!p.includes(k));
    assert(other.length===4&&xor(other)===0&&other.includes(j));
    result.planeIncidences++;
   }
   assert.equal(counts.size,incident.length);
   for(const c of incident)assert.equal(counts.get(c.join(',')),4);
   result.partitions++;
  }
  for(let k=0;k<28;k++){
   const a=range(n).map(()=>BigInt(rnd(25))),v=direct(a);
   assert.equal(v,poly(a,G).total);result.energyTests++;
   for(let h=1;h<n;h++){
    const w=direct(compress(a,h));assert(w>=v);result.compressions++;
    if(w>v)result.strict++;
   }
   const t=range(n-1).map(()=>BigInt(rnd(4))).sort((u,v)=>Number(v-u));
   if(k===0)t.fill(0n),t[0]=21n;
   if(k===1)t.fill(0n);
   assert(sum(t.map(x=>x*x))<=441n);
   const b=[k%2?99n:100n,...t],{grad,total}=poly(b,G,true);
   assert.equal(total,direct(b));
   const g=grad.map((x,i)=>x-(i===0?6n*100n**7n:48n*b[i]**3n*100n**4n));
   for(let i=1;i<n;i++){assert(g[i-1]>=g[i]);result.gradientTests++;}
  }
 }
 console.log(JSON.stringify(result,null,2));
}
