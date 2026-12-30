'use strict';
const assert=require('node:assert/strict');
// Uniform search for one row without distance 2, all q>(7/4)^n.
// Need[i] is a rounded-down deficit in units of 1/M.
const M=100000000;
const fib=[0,1];while(fib.length<36)fib.push(fib.at(-1)+fib.at(-2));
function gcd(x,y){while(y){let z=x%y;x=y;y=z}return x}
function ceil(a,b){
 const k=Math.ceil(a/b);
 if(!(Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&Number.isSafeInteger(k*b)&&k*b>=a&&(k-1)*b<a))throw Error('round');
 return k;
}
function check(n){
 const DEPTH=n,LIMIT=500000,WIDTH=n<=13?1:n<=18?35:n<=22?100:500;
 const D=Number(7n**BigInt(n)/4n**BigInt(n))+1;
 const C=ceil(3*M,2*D),half=Math.floor(D/2),ceilHalf=ceil(M,2)+ceil(6*M,D*D);
 const R=[1],need=[M],cap=[ceil(2*M,D)+C],banned=new Set([1,2]);
 const counts=Array(n+1).fill(0);
 let nodes=0,stuck=null,largest=1;
 const top=[0];for(let i=1;i<=n;i++)top.push(top.at(-1)+ceil(M,i+1)+C);
 const inv=r=>ceil(M,r);
 const inc=new Float64Array(n*n);
 function add(y,k){
   if(y>largest)largest=y;
   let s=M;
   for(let i=0;i<k;i++){
      const x=R[i],g=gcd(x,y);
      const f=x===g?inv(y/x)+ceil(3*M*(y/x),D*D):Math.min(ceilHalf,ceil(M*x,g*D-y)+C);
      const h=y===g?inv(x/y)+ceil(3*M*(x/y),D*D):Math.min(ceilHalf,ceil(M*y,g*D-x)+C);
      inc[k*n+i]=f;need[i]-=f;s-=h;
   }
   cap[k]=ceil(2*M*y,D)+C;need[k]=s;R[k]=y;
 }
 // Tail for l unseen values from the Fibonacci lemma. can() also
 // tries all splits between the next h values and the rest of the tail.
 const tail=Array(n+1);tail[0]=0;
 for(let i=1;i<=n;i++)tail[i]=ceil(M*15*fib[i+2],D);
 let lower=2;
 function can(k,y){
    const l=n-k;
    for(let i=0;i<k;i++){
      const x=R[i],s=need[i];
      if(s<=l*cap[i])continue;
      if(x*tail[l]<s)return false;
      let j=ceil(y,x),best=0;
      for(let h=1;h<=l;h++){
         best+=Math.max(cap[i],inv(j++)+C);
         if(best+x*tail[l-h]<s)return false;
         if(best>=s)break;
      }
    }
    return true;
 }
 function ordered(k){
   counts[k]++;nodes++;
   const first=Math.max(3,R[k-1]+1);
   if(!can(k,first))return;
   if(k>=DEPTH||first>=LIMIT||can(k,first+WIDTH)){
     lower=first-1;visit(k);return;
   }
   for(let y=first;y<first+WIDTH;y++){
     if(y>first&&!can(k,y))break;
     if(2*y>=D)throw Error('order range');
     add(y,k);ordered(k+1);
     for(let i=0;i<k;i++)need[i]+=inc[k*n+i];
     if(stuck)break;
   }
 }
 // Freeze the sorted initial segment. Choose a row whose unfilled
 // demand forces another ordinary integer multiple; branch on the least.
 function visit(k){
   counts[k]++;nodes++;
   let a=0,hi=0,limit=0,l=n-k;
   for(let i=0;i<k;i++){
     const s=need[i];
     if(s>top[l])return;
     if(s>l*cap[i]){
       let poss=0,r=ceil(lower+1,R[i]);
       if(r<2)r=2;
       for(let u=0;u<l;u++){
         while(banned.has(r*R[i]))r++;
         poss+=Math.max(cap[i],inv(r++)+C);
         if(poss>=s)break;
       }
       if(poss<s)return;
     }
     if(s>hi&&s>l*cap[i]){a=R[i];hi=s;limit=cap[i]}
   }
   if(!a){stuck=R.slice(0,k);return}
   const undo=[];
   for(let j=2;(hi-l*C)*j<=l*M;j++){
     let x=a*j;
     if(x<=lower||banned.has(x))continue;
     let best=0;
     for(let u=j;u<j+l;u++)best+=Math.max(limit,inv(u)+C);
     if(best<hi)break;
     if(x>=D/2)throw Error('range');
     banned.add(x);undo.push(x);add(x,k);visit(k+1);
     for(let i=0;i<k;i++)need[i]+=inc[k*n+i];
     if(stuck)break;
   }
   for(let u of undo)banned.delete(u);
 }
 ordered(1);
 return {n,D,nodes,counts,largest,stuck};
}
const results=[];
for(let n=11;n<=30;n++){
   const r=check(n);
   assert.equal(r.stuck,null);
   if(process.env.PROGRESS)console.error(n,r.nodes,r.largest);
   results.push(r);
}
console.log(JSON.stringify(results,null,2));
