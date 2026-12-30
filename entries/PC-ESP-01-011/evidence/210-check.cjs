'use strict';
// Integer checks of the local estimates in 210. Node.js, no packages.
const assert=require('node:assert/strict');
const {sum,range,geometry,poly,direct,compress,xor}=require('./206-check.cjs');
let seed=410210;
const rnd=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed>>>8)%n;};
const desc=(a,b)=>Number(b-a);
const norm2=a=>sum(a.map(x=>x*x));
const fourth=a=>sum(a.map(x=>x**4n));
const anchor=a=>direct(a)-direct(a.with(0,0n));
const clip=(a,b)=>a.map((x,i)=>!i?x:x>b?x-b:0n);
const tests={labels:[],fano:0,pairings:0,gradients:0,compressions:0,strictClips:0,
  clippedFullSort:0,spectral:0,principal:0,window:0,constants:true};
// Numerical margins are tested as integer inequalities with common denominators.
assert(8n*99n**7n-56n*21n**3n*100n**4n-168n*21n**5n*100n**2n-1344n*21n**6n*100n>6n*100n**7n);
assert(14n*99n**4n-28n*21n**2n*100n**2n>12n*100n**4n);
assert(56n**2n*4n**5n<=67n**2n*3n**6n);
assert(14n*4n**4n<45n*3n**4n);
assert(67n**2n<=4n*1123n && 1123n+25n*45n<=25n*90n);
assert(716n*6n*4n<150n*625n && 1200n-716n>400n);
for(let j=1;j<8;j++){
 const a=range(8).filter(x=>x!==0&&x!==j);
 let count=0;
 for(let k=0;k<64;k++){
   const p=a.filter((_,i)=>(k>>i)&1),q=a.filter((_,i)=>!((k>>i)&1));
   if(p.length===3&&xor(p)&&xor(q))count++;
 }
 assert(count>0);tests.fano++;
}
for(const n of [2,4,8,16,32]){
 const G=geometry(n);
 tests.labels.push(n);
 const planes=G.planes.filter(p=>p[0]===0);
 for(const c of G.cubes)if(c[0]===0){
  for(const i of c.slice(1))for(const j of c.slice(1))if(i!==j){
   const q=planes.filter(p=>p.includes(i)&&!p.includes(j)&&p.every(x=>c.includes(x)));
   const outside=c.filter(x=>x!==0&&x!==i&&x!==j&&x!==(i^j));
   assert.equal(q.length,2);
   assert.deepEqual(q.flat().filter(x=>x!==i&&x!==0).sort(desc),outside.sort(desc));
   tests.pairings++;
  }
 }
 for(let trial=0;trial<16;trial++){
  const t=range(n-1).map(()=>BigInt(rnd(4)));
  if(trial===0){t.fill(0n);t[n-2]=21n;}
  if(trial===1)t.fill(0n);
  assert(norm2(t)<=441n);
  const a=[trial%2?99n:100n,...t],b=a.slice().sort(desc);
  const x=poly(b,G,true),y=poly(b.with(0,0n),G,true);
  assert.equal(x.total-y.total,anchor(b));
  const g=x.grad.map((v,i)=>i?v-y.grad[i]-48n*b[i]**3n*100n**4n:v-6n*100n**7n);
  for(let i=1;i<n;i++){assert(g[i-1]>=g[i]);tests.gradients++;}
  const val=anchor(a),gain=anchor(b)-val;
  for(const cut of [0n,1n,2n,3n]){
   const u=clip(a,cut),v=clip(b,cut),start=anchor(u);
   assert(gain>=anchor(v)-start&&anchor(v)>=start);
   assert(gain>=direct(u.with(0,0n))-direct(v.with(0,0n)));
   tests.clippedFullSort++;
   for(let h=1;h<n;h++){
    const cu=compress(u,h),ca=compress(a,h);
    assert.deepEqual(cu,clip(ca,cut));
    const before=anchor(ca)-val,after=anchor(cu)-start;
    assert(before>=after&&after>=0n);tests.compressions++;
    if(before>after)tests.strictClips++;
   }
  }
 }
}
// T is a direct sum of 2x2 PSD blocks with eigenvalues 25x,25y,
// rotated by a 3:4:5 orthogonal matrix. Every principal spectrum is explicit.
for(const n of [2,4,8,16,32,64])for(let s=0;s<60;s++){
 const c=[],q=[],off=[];
 for(let i=0;i<n;i+=2){
  const x=BigInt(rnd(13)),y=BigInt(rnd(13));
  c.push(9n*x+16n*y,16n*x+9n*y);
  q.push(25n*x,25n*y);off.push(12n*(x-y));
 }
 const order=range(n).sort((i,j)=>desc(c[i],c[j]));
 const d=order.map(i=>c[i]),l=q.slice().sort(desc),D=fourth(q)-fourth(c);
 assert.equal(norm2(q),norm2(c)+2n*norm2(off));
 assert(D>=2n*fourth(off));
 assert(D>=fourth(l.map((v,i)=>v-d[i])));
 tests.spectral++;
 const a=l.map(x=>x>0n?x-1n:0n);
 for(let k=0;k<=n;k++){
  const I=new Set(order.slice(0,k)),rho=[];
  let removed=0n;
  for(let i=0;i<n;i+=2){
   if(!I.has(i)&&!I.has(i+1))rho.push(q[i],q[i+1]);
   else{
    if(!I.has(i))rho.push(c[i]);
    if(!I.has(i+1))rho.push(c[i+1]);
    removed+=2n*off[i/2]**2n;
   }
  }
  assert(removed**2n<=4n*BigInt(k)*D);
  rho.sort(desc);
  assert.equal(rho.length,n-k);
  assert(rho.every((x,i)=>x>=l[k+i]&&x<=l[i]&&x>=a[k+i]));
  const err=norm2(rho.map((x,i)=>x-a[i+k]));
  assert(err<=norm2(q)-norm2(a)+norm2(a.slice(0,k))-norm2(d.slice(0,k)));
  tests.principal++;
  if(k<n){
   const b=a.slice(k),pad=Array(k+1).fill(0n);
   const shift=[...pad,...b],base=[...b,...pad];
   assert(norm2(shift.map((v,i)=>v-base[i]))<=2n*BigInt(k+1)*a[k]**2n);
   assert(norm2(clip([999n,...d],d[k]).slice(1).map((v,i)=>v-(i<k?d[i]:0n)))<=BigInt(k)*d[k]**2n);
   tests.window++;
  }
 }
}
console.log(JSON.stringify(tests,null,2));
