'use strict';
const fs=require('node:fs'),path=require('node:path'),a=require('node:assert/strict');
const {M,minimum,exceptional,smallPlus}=require('./173-interval.cjs');
const load=f=>fs.readFileSync(path.join(__dirname,'173-'+f),'utf8').trim();
const json=f=>JSON.parse(load(f+'.json'));
const gcd=(u,v)=>v?gcd(v,u%v):u;
const cs=load('sharp.jsonl').split(/\r?\n/).map(JSON.parse);
const js=json('fracsharp'),box=json('midsharp'),alt=json('midsharp2');
const goal=967n*M/1000n;
a.deepEqual([box.first,box.last,box.tests],[2048,65535,997666]);
a.deepEqual([alt.L,alt.R,alt.total],[box.first,box.last,box.tests]);
a.ok(box.worst[0].e<967000000);a.ok(alt.worst.value*1000<967*alt.scale);
a.deepEqual(box.misses,[]);
a.equal(js.by.length,2041);a.equal(cs.length,2041);
for(let q=7;q<=2047;q++){
  const t=cs[q-7],v=js.by[q-7];let size=0;
  for(let x=1;2*x<q;x++)if(gcd(x,q)===1)size++;
  for(let row of [t,v])a.deepEqual([row.q,row.B,row.N],[q,Math.floor(101*q/100),size]);
  a.equal(t.nodes,t.steps+1);a.ok(t.tests>=t.steps);
  a.equal(v.leaf,js.hits.filter(r=>r.q===q).length);
}
function check(hits){
 const good=[],plus=[],other=[],err=[],cache=new Set();
 for(let {q,A} of hits){
   a.ok(Number.isInteger(q)&&q>=7&&q<=2047);
   a.ok(A.length>=3&&A.every((x,i)=>Number.isInteger(x)&&x*2<q&&x>0&&gcd(q,x)===1&&(!i||x>A[i-1])));
   a.ok(100*A.reduce((s,x)=>s+x)<=101*q);
   const key=q+' '+A.join(',');a.ok(!cache.has(key));cache.add(key);
   const k=A.length,R=A.slice(0,k-1).every((x,i)=>x===2**i);
   if(R&&q===2**k-1&&A.at(-1)===2**(k-1)-1){good.push(q);continue}
   if(R&&q===2**k+1&&A.at(-1)===2**(k-1)&&k>=5){plus.push(q);continue}
   const x=minimum(q,A);
   if(BigInt(x.upper)<goal)err.push(x);
   else {a.ok(BigInt(x.lower)>=goal);other.push(x)}
 }
 good.sort((a,b)=>a-b);plus.sort((a,b)=>a-b);other.sort((a,b)=>a.A.at(-1)-b.A.at(-1));
 a.deepEqual(good,[7,15,31,63,127,255,511,1023,2047]);
 a.deepEqual(plus,[33,65,129,257,513,1025]);
 a.deepEqual(other,exceptional);
 return {records:cache.size,accepted:good.length+plus.length+other.length,minus:good,plus,other,excluded:err};
}
const sum=(A,k)=>A.reduce((s,r)=>s+r[k],0);
const C=check(cs.flatMap(t=>t.hits.map(A=>({q:t.q,A})))),J=check(js.hits);
const proof={small:{first:7,last:2047,moduli:2041,scale:String(M),threshold:String(goal),smallPlus,
 increasing:{nodes:sum(cs,'nodes'),tests:sum(cs,'tests'),depth:Math.max(...cs.map(t=>t.maxSize)),...C},
 fractional:{nodes:sum(js.by,'visits'),tests:sum(js.by,'comparisons'),depth:Math.max(...js.by.map(t=>t.deepest)),...J}},
 middle:{first:box.first,last:box.last,pairs:box.tests,maxima:[box.worst[0],alt.worst],scales:[1e9,alt.scale]}};
console.log(JSON.stringify(proof,null,2));
