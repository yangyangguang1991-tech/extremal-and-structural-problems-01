'use strict';
// Direct checks in the cyclic group ring, without trigonometry or prime fields.
const assert=require('node:assert/strict');
const mod=(x,q)=>(x%q+q)%q;
const inv=(x,q)=>{
 let a=x,b=q,c=1,d=0;
 while(b){let t=Math.trunc(a/b);[a,b]=[b,a-t*b];[c,d]=[d,c-t*d]}
 assert.equal(a,1);return mod(c,q);
};
let checks=0,positions=0;
const sample=[];
for(let k=6;k<=20;k+=2){
 const q=(2**k-1)/3;
 for(const a of [1,-1,5,7]) {
    const mul=mod(a,q);
    if(q%Math.abs(a)===0&&Math.abs(a)!==1)continue;
    for(const s of [-1,0,1]){
       const f=new Int32Array(q);
       for(let i=0;i<k;i++){
          const u=mod(mul*2**i,q),b=inv(u,q);
          const v=mod(((u%2?u+q:u)/2)+10+mul*((1-(-2)**i)/3)*s,q);
          let pos=v;
          for(let j=0;j<b;j++){f[pos]++;pos=(pos+u)%q}
          assert.equal(pos,(v+1)%q);
       }
       const m=f[0];assert.ok(f.every(x=>x===m));checks++;positions+=q;
       sample.push({k,q,a,s,level:m});
    }
 }
}
console.log(JSON.stringify({checks,positions,sample},null,2));
