'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
function records(f){return fs.readFileSync(path.join(__dirname,f+'.jsonl'),'utf8').trim().split(/\r?\n/).map(x=>JSON.parse(x))}
const a=records('178-small'),b=new Map(records('174-desc').map(x=>[x.q,x.hits]));
assert.equal(a.length,682);
let total={nodes:0,choices:0,checks:0,depth:0},cycles=[];
for(let [j,{q,nodes,choices,checks,depth,hits}] of a.entries()){
   assert.equal(q,9+6*j);
   assert.deepEqual(hits,b.get(q));
   for(let list of hits){
     let n=list.length,sign=q-2**n;
     assert.equal(Math.abs(sign),1);
     const dyad=Array.from({length:n},(_,i)=>Math.min(2**i,q-2**i));
     assert.deepEqual(list,dyad);
     for(let x of list)assert.ok(list.includes(Math.min(2*x,q-2*x)));
     assert.ok(list.reduce((s,t)=>s+t,0)<q);
     if(sign===-1)assert.equal(q-2*list[n-2],list[n-1]);
     cycles.push({q,n,sign})
   }
   total.nodes+=nodes;total.choices+=choices;total.checks+=checks;
   total.depth=Math.max(total.depth,depth);
}
console.log(JSON.stringify({count:a.length,total,cycles},null,2))
