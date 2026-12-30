'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
function get(f){return fs.readFileSync(path.join(__dirname,f+'.jsonl'),'utf8').trim().split(/\r?\n/).map(line=>JSON.parse(line))}
const old=get('174-desc'),four=get('180-four'),one=get('180-one'),rest=get('180-rest');
const gcd=(a,b)=>b===0?a:gcd(b,a%b);
const qlist=Array.from({length:8192-6},(_,j)=>7+j);
assert.deepEqual(old.map(x=>x.q),qlist.slice(0,4096-6));
const wanted=qlist.filter(q=>gcd(q,6)===1);
for(const source of [one,four])assert.deepEqual(source.map(x=>x.q),wanted);
assert.deepEqual(rest.map(x=>x.q),qlist.filter(q=>gcd(q,6)>1));
const all=one.concat(rest).sort((a,b)=>a.q-b.q);
assert.deepEqual(all.map(x=>x.q),qlist);
for(let i=0;i<old.length;i++)assert.deepEqual(old[i].hits,all[i].hits);
const diff=[],cycles=[];
for(let i=0;i<wanted.length;i++){
   assert.equal(four[i].count,one[i].count);
   if(JSON.stringify(four[i].hits)!==JSON.stringify(one[i].hits))diff.push({q:wanted[i],four:four[i].hits,one:one[i].hits});
}
assert.deepEqual(diff,[{q:11,four:[],one:[[1,2,3,4]]}]);
const phi=Array.from({length:8193},(_,i)=>i);
for(let p=2;p<=8192;p++)if(phi[p]===p)for(let j=p;j<=8192;j+=p)phi[j]-=phi[j]/p;
for(const {q,count,nodes,choices,depth,hits} of all){
   assert.equal(2*count,phi[q]);assert(nodes>0&&choices>=0&&depth>=0);
   for(const a of hits){
     if(q===11)continue;
     const k=a.length;
     assert(k>=3&&Math.abs(q-2**k)===1);
     assert.deepEqual(a,Array.from({length:k},(_,i)=>Math.min(2**i,q-2**i)));
     assert(a.reduce((x,y)=>x+y,0)<q);
     for(let x of a){assert.equal(gcd(x,q),1);assert(a.includes(Math.min(2*x,q-2*x)))}
     if(q===2**k-1)assert.equal(q-2*a[k-2],a[k-1]);
     cycles.push({q,k,sign:q-2**k});
   }
}
function stats(a){
 const sum=name=>a.reduce((s,row)=>s+row[name],0);
 const count=a.reduce((s,row)=>s+row.hits.length,0);
 return {moduli:a.length,nodes:sum('nodes'),choices:sum('choices'),maxDepth:Math.max(...a.map(t=>t.depth)),sets:count}
}
// The exceptional row at 11 has labels 3, 4, 5. Bounds use 3.14159<pi<3.14160.
const D=1100000n;
const T=x=>5040n*x*D**6n-840n*x**3n*D**4n+42n*x**5n*D**2n;
const n=T(314160n),scale=10n**18n;
const w=[3n,4n,5n].reduce((s,r)=>{
 const x=314159n*r,t=T(x)-x**7n;assert(t>0n);return s+(n*scale+t-1n)/t;
},0n);
assert(w<scale);
console.log(JSON.stringify({all:stats(all),fresh:stats(all.filter(x=>x.q>4096)),one:stats(one),four:stats(four),rest:stats(rest),compareOld:old.length,diff,elevenTimes1e18:String(w),cycles},null,2));
