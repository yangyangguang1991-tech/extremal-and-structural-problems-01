'use strict';
// A second enumeration. Do not fix a representative of a rotation class.
// Count all words with a marked starting point, weighted by inverse period.
const assert=require('node:assert/strict');
const byQ=new Map(),divisors=new Map();
let generated=0,classes=0,rawCycles=0;
function check(p,n,word){
 generated++;
 let order=n;
 for(let j=1;j<=n;j++)if(n%j===0){
   let ok=true;for(let i=j;i<n;i++)if(word[i]!==word[i-j]){ok=false;break}
   if(ok){order=j;break}
 }
 // use an integer multiplier divisible by every possible orbit size
 const weight=12252240/order;
 assert.ok(Number.isInteger(weight));classes+=weight;
 if(!divisors.has(p)){
   let set=new Set();
   for(let a of [p-1,p+1])for(let d=1;d*d<=a;d++)if(a%d===0){
     if(d>=7&&d<8800)set.add(d);
     if(a/d>=7&&a/d<8800)set.add(a/d);
   }
   divisors.set(p,[...set]);
 }
 moduli:for(const q of divisors.get(p)){
    let a=1,t=[];
    for(let i=0;i<n;i++){
       let z=a*word[i]%q;
       a=2*z<q?z:q-z;
       if(t.includes(a))continue moduli;
       t.push(a);
    }
    assert.equal(a,1);
    // Test the absence of a chord by comparing all ordered pairs.
    for(let j=0;j<n;j++){
       const b=t[j]*(5-word[(j+1)%n])%q;
       if(t.includes(b)||t.includes(q-b))continue moduli;
    }
    if(!byQ.has(q))byQ.set(q,0);
    byQ.set(q,byQ.get(q)+weight);rawCycles++;
 }
}
function recur(n,p,has3,W){
 if(n>=2&&has3)check(p,n,W);
 if(n===18)return;
 for(let x of [2,3]){W.push(x);recur(n+1,p*x,has3||x===3,W);W.pop()}
}
recur(0,1,false,[]);
const den=12252240;
const roots=Array.from(byQ,([q,v])=>[q,v/den]).sort((a,b)=>a[0]-b[0]);
assert.ok(roots.every(row=>Number.isInteger(row[1])));
assert.ok(Number.isInteger(classes/den));
const count=roots.reduce((a,r)=>a+r[1],0);
console.log(JSON.stringify({generated,words:classes/den,rawCycles,count,roots}));
