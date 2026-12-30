'use strict';
// Fixed-basis obstruction. Only integers are used. Every diagonal entry is stored doubled.
const assert=require('node:assert/strict');
const seq=n=>Array.from({length:n},(_,i)=>i),v=seq(8);
const sub=(a,b)=>[...a].every(i=>b.includes(i)),comp=f=>v.filter(i=>!f.includes(i)).join('');
const choose=k=>seq(256).map(m=>v.filter(i=>(m>>i)&1).join('')).filter(f=>f.length===k);
const f4=choose(4),planes=f4.filter(f=>[...f].reduce((t,i)=>t^Number(i),0)===0);
const swap=f=>[...f].map(i=>i==='3'?'4':i==='4'?'3':i).sort().join('');
const alt=planes.map(swap);
const p=['0135','0246','1237'],q=p.map(swap);
const blocks=[['0123','0124','3567','4567'],p,q,p.map(comp),q.map(comp),
 ...['0167','0257','0347'].map(f=>[f,comp(f)])];
const scale=j=>j<5?1:2;
const support=blocks.flat();
assert.equal(new Set(support).size,22);
const doubled=f=>{let j=blocks.findIndex(b=>b.includes(f));return j<0?0:scale(j);};
const sum=a=>a.reduce((x,y)=>x+y,0);
for(const f of f4)assert.equal(doubled(f),Number(planes.includes(f))+Number(alt.includes(f)));
assert.equal(sum(f4.map(doubled)),28);
let scalar=0,occupation=0;
const check=(test,right)=>{assert.equal(sum(f4.filter(test).map(doubled)),2*right);scalar++;};
for(const t of choose(3)){
 check(f=>sub(t,f),1);check(f=>sub(f,comp(t)),1);
}
for(const h of choose(6))for(const i of h)check(f=>f.includes(i)&&sub(f,h),2);
for(const [j,block] of blocks.entries())for(const i of v)for(const occurs of [true,false]){
  assert(scale(j)*block.filter(f=>f.includes(i)===occurs).length<=2);occupation++;
}
assert.equal(scalar,280);assert.equal(occupation,128);
const ex=[4,3,3,2,2,1,1,0],pow=f=>sum([...f].map(i=>ex[i]))-8;
const columns=[...new Set(support)].sort();
const diff={},linear={};
const add=(obj,i,c)=>obj[i]=(obj[i]||0)+c;
for(const f of columns)add(linear,2*pow(f),doubled(f));
for(const f of planes)add(linear,2*pow(f),-2);
assert(Object.values(linear).every(x=>x===0));
const square=(a,c)=>{for(const f of a)for(const g of a)add(diff,pow(f)+pow(g),c);};
blocks.forEach((b,j)=>square(b,scale(j)**2));
planes.filter(f=>f.includes('0')).forEach(f=>square([f,comp(f)],-4));
for(const e of Object.keys(diff))if(diff[e]===0)delete diff[e];
assert.deepEqual(diff,{'-2':8,0:-28,2:8});
const spectrum=s=>blocks.map((g,j)=>g.reduce((r,f)=>r+BigInt(scale(j))*BigInt(s)**BigInt(pow(f)+8),0n));
const xs=spectrum(2);
assert(xs.slice(1).every(x=>x<xs[0]));
const Q=sum(blocks[0].filter(f=>sub('012',f)).map(f=>doubled(f)*(f==='0124'?3:1)));
assert.equal(Q,4);
// In the aligned basis b'_0123=1, b'_0135=1/2 for all input phases.
assert.equal(doubled('0123')+doubled('0124'),2);
assert.equal(doubled('0135'),1);assert.equal(doubled('0145'),1);
assert(!blocks.some(a=>a.includes('0135')&&a.includes('0145')));
const s=2n,delta=s**16n;
const difference=sumBig(xs.map(x=>x*x))-4n*sumBig(planes.filter(f=>f.includes('0')).map(f=>(s**BigInt(pow(f)+8)+s**BigInt(pow(comp(f))+8))**2n));
function sumBig(a){return a.reduce((x,y)=>x+y,0n);}
assert.equal(difference,6n*delta);
console.log(JSON.stringify({dimension:blocks.length,nonzero:support.length,scalar,occupation,
 timesFourNormalizedTraceSquareDifference:diff,atS2:{delta:String(delta),twiceEigenvalues:xs.map(String),
 differenceOfZ:String(difference),Q:Q/2,maxQ:1,rotatedTriple013LowerBound:'3/2',maxTriple:1}},null,2));
