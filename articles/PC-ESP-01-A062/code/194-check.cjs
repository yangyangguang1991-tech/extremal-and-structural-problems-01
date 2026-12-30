'use strict';
// Use three exact evaluations to reconstruct each quadratic Bernstein expression.
const {counters,checkProof,four,planes,sets,mask}=require('./189-check.cjs');
const {cb,frame,state,pauli,report}=require('./186-frames.cjs');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const edges=[0,12,18,20,21,24],orders=['6542310','6542310','5642310','5462310','4562310'];
const flags=['0123','0145','0167','0246','0257','0347','0356'].map(mask);
assert.deepEqual(new Set(flags.flatMap(i=>[i,255-i])),new Set(planes));
const buf=fs.readFileSync(path.join(__dirname,'194-dual.json')),data=JSON.parse(buf);
assert.equal(data.length,15);
function evalAt(a,b){
 const x=[],z=[8n,7n,6n,5n,4n,3n,2n,a];
 for(const m of four)x[m]=sets[m].reduce((t,i)=>t*z[i],m<128?b:1n);
 return {x,pairs:flags.map(m=>x[m]+x[255-m]),target:28n*planes.reduce((s,m)=>s+x[m]**2n,0n)+224n*x[15]*x[240]};
}
function row(a,b,order){
 const {x,pairs,target}=evalAt(a,b),nodes=[0n];
 for(const k of order){const h=pairs[k];nodes.push(nodes.at(-1)/2n+h,2n*h);}
 assert.equal(nodes.at(-1),2n*pairs[0]);
 const w=[],q=[];
 for(let j=0;j<14;j++){
   const l=nodes[j],r=nodes[j+1];
   q.push(4n*l*r);
   for(const m of four)w.push(8n*(l+r)*x[m]+12n*x[m]*x[m]);
 }
 return [...w,...q,target];
}
const totals=counters();
for(let i=0;i<5;i++){
 const a=BigInt(edges[i]),b=BigInt(edges[i+1]),o=orders[i];
 assert.equal([...o].sort().join(''),'0123456');
 const L=row(a,12n,o),R=row(b,12n,o),T=row(a+b,24n,o);
 const mix=T.map((v,k)=>v-L[k]-R[k]);
 for(const [j,arr] of [L,mix,R].entries()){
   const d=j===2?1n:0n;
   const need=[];
   for(let k=0;k<14;k++){
     const v=[];
     for(const [l,m] of four.entries())v[m]=arr[70*k+l]-d;
     need.push(v);
   }
   checkProof(data[3*i+j],need,arr.slice(980,994),arr[994]-14n*d,totals);
 }
}
function gcd(x,y){return y?gcd(y,x%y):x;}
const results=[];
for(const last of [1,6,12,15,18,19,20,21,22,24]){
 let a=[96,84,72,60,48,36,24,last];
 const d=a.reduce(gcd);a=a.map(i=>i/d);
 const v=cb(a).bound,n=BigInt(a.reduce((s,x)=>s+x*x,0))**4n,g=gcd(v,n);
 for(const [m,k] of [[8,8],[16,8]]){
   assert.equal(pauli(state(frame(m,0),frame(k,0),a)),v);
   const t=state(frame(m,1),frame(k,1),a);
   assert(pauli(t)<=v*t.scale**8n);
 }
 results.push({tail:last+'/12',purity:(v/g)+'/'+(n/g)});
}
console.log(JSON.stringify({totals,pauliTerms:report.pauliTerms,results,sha256:crypto.createHash('sha256').update(buf).digest('hex')},null,2));
