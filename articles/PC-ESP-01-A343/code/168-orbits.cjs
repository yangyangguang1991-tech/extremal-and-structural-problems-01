'use strict';
// Check the post-processing of a single doubling orbit independently.
// Every possible q divides 2^n-1 or 2^n+1. Compare all unsigned lifts through
// n=17, and all positive lifts of the low-sum orbits by branch-and-bound.
const assert=require('node:assert/strict');
const gcd=(x,y)=>y?gcd(y,x%y):x;
const output=[];
for(let n=3;n<=17;n++){
 const target=2**n-1,qs=new Set();
 for(let k of [target,target+2])for(let f=1;f*f<=k;f++)if(k%f===0)
   for(let q of [f,k/f])if(BigInt(q)*4n**BigInt(n)>7n**BigInt(n))qs.add(q);
 const hits=[];let count=0;
 for(let q of qs){
   const used=new Set();
   for(let i=1;i*2<q;i++)if(gcd(i,q)===1&&!used.has(i)){
      let x=i,B=[];
      do{used.add(x);B.push(x);x=Math.min(x*2,q-2*x)}while(x!==i);
      if(B.length!==n)continue;
      count++;
      const total=B.reduce((s,y)=>s+y,0);
      if(total>q)continue;
      const answer=[];
      function choose(j,s,A){
         if(s>q)return;
         if(j===n){answer.push(A.sort((x,y)=>x-y));return}
         choose(j+1,s,A.concat(B[j]));
         choose(j+1,s+q-2*B[j],A.concat(q-B[j]));
      }
      choose(0,total,[]);
      hits.push({q,B:B.slice().sort((a,b)=>a-b),total,answer});
   }
 }
 hits.sort((x,y)=>x.q-y.q);
 assert.deepEqual(hits.map(x=>x.q),[target,target+2]);
 let natural=Array.from({length:n},(_,i)=>2**i),changed=natural.slice();
 changed[n-1]--;
 assert.deepEqual(hits[0].answer,[changed,natural]);
 const increased=natural.slice();increased[n-1]++;
 assert.deepEqual(hits[1].answer,[natural,increased]);
 output.push({n,periods:[...qs].sort((a,b)=>a-b),count,hits});
}
console.log(JSON.stringify(output,null,2));
