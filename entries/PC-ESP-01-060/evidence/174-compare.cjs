'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const read=f=>fs.readFileSync(path.join(__dirname,'174-'+f),'utf8').trim();
const sparse=read('desc.jsonl').split(/\r?\n/).map(JSON.parse);
const dense=JSON.parse(read('dense.json'));
const {minimum,M}=require('./173-interval.cjs');
const gcd=(a,b)=>b?gcd(b,a%b):a;
assert.equal(dense.length,1018);assert.equal(sparse.length,4090);
const minus=[],plus=[],other=[];
for(let j=0;j<sparse.length;j++){
 const a=sparse[j],q=j+7;
 let count=0;for(let i=1;i*2<q;i++)if(gcd(i,q)===1)count++;
 assert.equal(a.q,q);assert.equal(a.count,count);assert.ok(a.nodes>0&&a.choices>=a.nodes-1);
 if(q<=1024){
   const b=dense[j];assert.equal(b.q,q);assert.deepEqual(b.hits,a.hits);
 }
 for(let A of a.hits){
   assert.ok(A.length>=3&&A.every((x,i)=>Number.isInteger(x)&&x>0&&2*x<q&&gcd(x,q)===1&&(!i||x>A[i-1])));
   assert.ok(A.reduce((r,t)=>r+t)<q);
   const n=A.length;
   if(A.slice(0,-1).every((x,i)=>x===2**i)){
     if(q===2**n-1&&A[n-1]===2**(n-1)-1){minus.push(q);continue}
     if(q===2**n+1&&A[n-1]===2**(n-1)){plus.push(q);continue}
   }
   // 173 uses x/y. Invert all representatives to check y/x.
   const inv=A.map(x=>{for(let b=1;b*2<q;b++)if((b*x)%q===1||(b*x)%q===q-1)return b;throw Error('unit')});
   const iv=minimum(q,inv);assert.ok(BigInt(iv.upper)<M);
   other.push({q,A,inv,row:A[inv.indexOf(iv.row)],upper:iv.upper,scale:String(M)});
 }
}
assert.deepEqual(minus,[7,15,31,63,127,255,511,1023,2047,4095]);
assert.deepEqual(plus,[33,65,129,257,513,1025,2049]);
assert.equal(other.length,1);assert.equal(other[0].q,11);
const sum=(A,k)=>A.reduce((v,x)=>v+x[k],0);
const totals={sparse:{moduli:sparse.length,nodes:sum(sparse,'nodes'),choices:sum(sparse,'choices'),tests:sum(sparse,'checks'),depth:Math.max(...sparse.map(a=>a.depth))},
 dense:{moduli:dense.length,nodes:sum(dense,'steps'),choices:sum(dense,'cand'),tests:sum(dense,'calls'),depth:Math.max(...dense.map(a=>a.peak))},
 minus,plus,other};
console.log(JSON.stringify(totals,null,2));
