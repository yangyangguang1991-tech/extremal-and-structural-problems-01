'use strict';
// Check every reported candidate and enumerate without pruning at small moduli.
const fs=require('node:fs'),assert=require('node:assert/strict');
const data=JSON.parse(fs.readFileSync('inclusive-check.py.stdout.txt','utf8'));
assert.equal(data.moduli,8186);
const hits=new Map();
const gcd=(x,y)=>y?gcd(y,x%y):x;
const canonical=a=>a.join(',');
for(const [q,a] of data.hits){
  if(!hits.has(q))hits.set(q,[]);
  hits.get(q).push(canonical(a));
  if(q===11){
     const x=a.includes(5)?2:3;
     const labels=a.filter(y=>x!==y).map(y=>{
       let z=1;while(z*x%q!==y)z++;
       return Math.min(z,q-z)
     }).sort();
     assert.deepEqual(labels,[3,4,5]);
  }else{
     assert.equal(Math.abs(q-2**a.length),1);
     assert.deepEqual(a,a.map((_,j)=>Math.min(2**j,q-2**j)));
  }
}
const want=new Map([[11,['1,2,3,4','1,2,3,5']]]);
for(const sign of [-1,1]){
  for(let k=sign===1?5:3;k<=(sign===1?12:13);k++){
    const q=2**k+sign;
    want.set(q,[canonical(Array.from({length:k},(_,j)=>Math.min(2**j,q-2**j)))]);
  }
}
for(const v of hits.values())v.sort();
assert.deepEqual(hits,want);
let sets=0,survive=0;
for(let q=7;q<=80;q++){
 const a=Array.from({length:Math.floor((q-1)/2)},(_,i)=>i+1).filter(x=>gcd(q,x)===1);
 const weights=a.map(x=>a.map(y=>{
    if(x===y)return 0;
    let t=2;while(x*t%q!==y)t++;
    const r=BigInt(Math.min(t,q-t)),n=BigInt(q);
    const d=r*(3n*n*n-5n*r*r);
    return Number((300000000n*n*n+d-1n)/d);
 }));
 const included=[],passed=[];
 function visit(start,left){
    if(included.length>=3){
       sets++;
       if(included.every(i=>included.reduce((s,j)=>s+weights[i][j],0)>=100000000)){
          survive++;
          passed.push(canonical(included.map(i=>a[i])));
       }
    }
    for(let i=start;i<a.length && a[i]<=left;i++){
      included.push(i);visit(i+1,left-a[i]);included.pop();
    }
 }
 visit(0,q);
 assert.deepEqual(passed.sort(),hits.get(q)||[]);
}
console.log(JSON.stringify({moduli:74,sets,survive,allCandidates:data.hits.length}));
