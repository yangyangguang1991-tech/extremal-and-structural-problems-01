'use strict';
// Exhaustive signed denominator check for q<=41, independent of gap bounds,
// prefix uniqueness tests and cycle anchoring. Force 1 by unit scaling.
const assert=require('node:assert/strict');
const summary=[],reps=new Map();
function canonical(q,A){
 let key;
 for(const a of A){
   let z=1;while(z*a%q!==1)z++;
   let s=A.map(y=>y*z%q).sort((a,b)=>a-b).join(',');
   if(key===undefined||s<key)key=s;
 }
 return key;
}
for(let q=7;q<=41;q++){
 let iv=[],U=[],cnt=0,accepted=0;
 let cap=[];
 for(let x=1;x<q;x++){
   for(let j=1;j<q;j++)if(j*x%q===1){iv[x]=j;break}
   if(2*x<q&&iv[x])U.push(x);
   const r=BigInt(Math.min(x,q-x)),Q=BigInt(q)**2n;
   const D=r*(39n*Q**2n-65n*r*r*Q+30n*r**4n);
   cap[x]=Number((390000000n*Q**2n+D-1n)/D);
 }
 for(let i=2;2*i<q;i++)cap[q-i]=cap[i]=Math.min(cap[i],cap[i-1]);
 const A=[1];
 function visit(i,sums){
   cnt++;
   if(A.length>=3&&A.every(x=>A.reduce((s,y)=>s+(x===y?0:cap[y*iv[x]%q]),0)>=10000000)){
     const S=new Set(A.map(x=>Math.min(x,q-x)));
     let loop=false;
     if(q%2)for(let x of S){
       let y=x;
       for(let j=1;j<=S.size;j++){
         y=y*2%q;if(!S.has(Math.min(y,q-y)))break;
         if(Math.min(y,q-y)===x)loop=true;
       }
     }
     if(!loop){
       accepted++;
       const code=canonical(q,A);
       const invSum=A.reduce((s,x)=>s+iv[x],0);
       const p=q===25?5:q;
       assert.ok(q===23||q===25);assert.notEqual(invSum%p,0);
       reps.set(q+'-'+code,{q,code});
     }
   }
   if(A.length===18)return;
   for(let j=i;j<U.length;j++)for(let x of [U[j],q-U[j]]){
     if(sums.has(q-x))continue;
     const next=new Set(sums);
     for(const y of sums)next.add((x+y)%q);
     A.push(x);visit(j+1,next);A.pop();
   }
 }
 visit(1,new Set([0,1]));
 summary.push({q,cnt,accepted});
}
console.log(JSON.stringify({summary,reps:[...reps.values()]},null,2));
