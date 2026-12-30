'use strict';
const assert=require('node:assert/strict');
const gcd=(x,y)=>y?gcd(y,x%y):x;
let words=0,valid=0;
const extras=[],types={twoMinus:[],twoPlus:[],threeMinus:[],threePlus:[],quotientMinus:[],quotientPlus:[]};
function leaf(k,c,s){
 words++;
 const b=2**k-s,g=gcd(c,b),m=c/g,q=b/g;
 if(q<7||m*2>=q)return;
 let x=m,total=0;
 for(let j=0;j<k;j++){
   if(x<m||(j&&x===m))return;
   total+=x;if(2*total>3*q)return;
   x=Math.min(2*x,q-2*x);
 }
 if(x!==m)return;
 valid++;
 for(const [condition,label,cost] of [
   [q===2**k-1&&m===1,'twoMinus',q-1],
   [q===2**k+1&&m===1,'twoPlus',q-2],
   [q===2**k-1&&m===3,'threeMinus',3*(q-3)/2],
   [q===2**k+1&&m===3,'threePlus',3*(q-3)/2],
   [3*q===2**k-1&&m===1,'quotientMinus',3*(q-1)/2],
   [3*q===2**k+1&&m===1,'quotientPlus',3*(q-1)/2]]){
   if(condition){assert.equal(total,cost);types[label].push(k);return}
 }
 extras.push({k,q,m,total});
}
function build(k,i,c,s,room){
 if(i===k){leaf(k,c,s);return}
 build(k,i+1,c,s,room);
 if(room>0)build(k,i+1,2**i-c,-s,room-1);
}
for(let k=3;k<32;k++)build(k,1,1,-1,4);
console.log(JSON.stringify({words,valid,types,extras},null,2));
