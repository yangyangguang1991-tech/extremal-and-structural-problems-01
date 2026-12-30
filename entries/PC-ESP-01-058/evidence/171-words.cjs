'use strict';
const assert=require('node:assert/strict');
const MAX=20,limit=165000,M=10**7;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ceil=(a,b)=>{let v=Math.ceil(a/b);assert.ok((v-1)*b<a&&v*b>=a&&Number.isSafeInteger(v*b));return v};
const inv=new Int32Array(limit+1);
for(let j=1;j<=limit;j++)inv[j]=ceil(M,j);
const bank=new Map(),rotations=Array(MAX+1).fill(0),neck=Array(MAX+1).fill(0);
for(let k=2;k<=MAX;k++){
   const block=Array.from({length:k+1},()=>[]);
   for(let i=1;i<2**k;i++){
      const s=i.toString(2).padStart(k,'0'),ss=s+s;
      let t=1;
      for(;t<k;t++)if(ss.slice(t,t+k)<s)break;
      if(t<k)continue;
      rotations[k]+=ss.indexOf(s,1);
      block[s.split('1').length-1].push([...s].map(x=>x==='1'?3:2));neck[k]++;
   }
   assert.equal(rotations[k],2**k-1);
   for(let b=1;b<=k;b++){
      const p=2**(k-b)*3**b,ds=new Set();
      for(let a of [p-1,p+1])for(let d=1;d*d<=a;d++)if(a%d===0){
         if(d>=39&&d<limit)ds.add(d);
         if(a/d>=39&&a/d<limit)ds.add(a/d);
      }
      for(let q of ds){
          if(!bank.has(q))bank.set(q,[]);
          bank.get(q).push(block[b]);
      }
   }
}
const histogram=()=>Array(MAX+1).fill(0);
const tries=histogram(),cycles=histogram(),seeds=histogram();
let maxQ=0,periods=0;
for(let [q,batch] of [...bank].sort((a,b)=>a[0]-b[0])){
   const norm=a=>Math.min(a%q,q-a%q);
   let first=[];
   for(let j=1;2*j<q&&first.length<MAX;j++)if(gcd(j,q)===1)first.push(j);
   if(first.length<19)continue;
   let width=Math.min(MAX,first.length);
   const C=ceil(3*M,2*q),roots=[];
   for(let group of batch)word:for(let A of group){
     const k=A.length;if(k>width)continue;
     tries[k]++;
     let x=1,R=[];
     for(let i=0;i<k;i++){
        if(R.includes(x))continue word;
        R.push(x);x=norm(x*A[i]);
     }
     assert.equal(x,1);
     for(let i=0;i<k;i++)if(R.includes(norm(R[i]*(5-A[i]))))continue word;
     cycles[k]++;
     // Existing distances around the cycle are products of consecutive labels.
     // Complete each row separately with the most favorable unused distances.
     for(let i=0;i<k;i++){
       let z=1,b=0,list=[];
       for(let j=0;j<k-1;j++){z=norm(z*A[(i+j)%k]);list.push(z);b+=inv[z]+C}
       for(let j=1,t=k;t<width;j++)if(!list.includes(first[j])){b+=inv[first[j]]+C;t++}
       if(b<M)continue word;
     }
     roots.push(R);seeds[k]++;
   }
   if(roots.length){periods++;maxQ=q;console.log(JSON.stringify({q,roots}));}
}
console.error(JSON.stringify({MAX,limit,periods,maxQ,neck,rotations,tries,cycles,seeds}));
