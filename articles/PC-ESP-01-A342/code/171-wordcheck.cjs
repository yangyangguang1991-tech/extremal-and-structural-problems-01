'use strict';
// Different combinatorial generation and end-to-end validation of the
// unweighted root list. Rotation representatives by the necklace recursion.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const read=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const load=f=>read(f).trim().split('\n').map(JSON.parse);
const main=JSON.parse(read('171-words.json'));
function gcd(x,y){while(y){const a=x%y;x=y;y=a}return x}
const M=10**7,rec=new Int32Array(165001);
for(let r=1;r<rec.length;r++)rec[r]=Math.floor((M+r-1)/r);
const pool=new Map(),u=Array(21).fill(0),v=u.slice(),tried=u.slice(),chordFree=u.slice(),good=u.slice();
for(let k=2;k<=20;k++){
 let W=[2];
 function generate(i,p){
   if(i>k){
     if(k%p!==0||!W.includes(3))return;
     let a=W.slice(1),product=a.reduce((a,b)=>a*b,1);
     u[k]++;v[k]+=p;
     if(!pool.has(product))pool.set(product,[]);
     pool.get(product).push(a);return;
   }
   W[i]=W[i-p];generate(i+1,p);
   if(W[i-p]===2){W[i]=3;generate(i+1,i)}
 }
 generate(1,1);
}
assert.deepEqual(u,main.neck);assert.deepEqual(v,main.rotations);
const stored=new Map();
for(const row of load('171-roots.jsonl')){
  const H=new Set(row.roots.map(r=>r.join(',')));
  assert.equal(H.size,row.roots.length);assert.ok(!stored.has(row.q));stored.set(row.q,H);
}
let groups=0,checked=0;
for(let q=39;q<165000;q++){
  let unit=[];
  for(let i=1;2*i<q&&unit.length<20;i++)if(gcd(q,i)===1)unit.push(i);
  if(unit.length<19)continue;
  let table=null;
  for(let [prod,words] of pool){
     if((prod+1)%q!==0&&(prod-1)%q!==0)continue;
     if(!table){table=new Int32Array((q+1)>>1);groups++}
     word:for(let w of words){
        const n=w.length;if(n>unit.length)continue;
        tried[n]++;
        let z=1,X=[];
        for(let a of w){
           z=z*a%q;
           const b=Math.min(z,q-z);
           if(X.includes(b))continue word;
           X.push(b);
        }
        assert.equal(X.at(-1),1);
        for(let j=0;j<n;j++){
           let r=X[j]*(5-w[(j+1)%n])%q;
           if(X.includes(r)||X.includes(q-r))continue word;
        }
        chordFree[n]++;
        for(const x of X){
           if(!table[x]){
             let a=q,b=x,s=0,t=1;
             while(b!==0){const j=Math.floor(a/b);[a,b]=[b,a-j*b];[s,t]=[t,s-j*t]}
             table[x]=(s+q)%q;assert.equal(table[x]*x%q,1);
           }
           let val=(unit.length-1)*Math.floor((3*M+2*q-1)/(2*q)),used=[];
           for(const y of X)if(y!==x){
              let t=table[x]*y%q;t=Math.min(t,q-t);
              val+=rec[t];used.push(t);
           }
           let missing=unit.length-n;
           for(let j=1;j<unit.length&&missing;j++)if(!used.includes(unit[j])){val+=rec[unit[j]];missing--}
           if(val<M)continue word;
        }
        X.unshift(X.pop());
        assert.ok(stored.get(q).delete(X.join(',')));good[n]++;checked++;
     }
  }
}
for(let H of stored.values())assert.equal(H.size,0);
assert.deepEqual(tried,main.tries);assert.deepEqual(chordFree,main.cycles);assert.deepEqual(good,main.seeds);
console.log(JSON.stringify({groups,checked,necklaces:u.reduce((a,b)=>a+b),chordFree:chordFree.reduce((a,b)=>a+b),tried:tried.reduce((a,b)=>a+b),periods:stored.size},null,2));
