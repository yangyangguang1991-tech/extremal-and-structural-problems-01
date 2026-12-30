'use strict';
// Derive candidate rows by (y,D,sign), not by factoring q-1 and q+1.
// Use y itself to delimit the only possible positive excess above the baseline.
const assert=require('node:assert/strict');
const sharp=process.argv.includes('--sharp');
const L=sharp?2048:1024,R=sharp?65535:16383,T=sharp?1000000:100000000;
const relax=process.argv.includes('--relax');
const G=Array.from({length:R+1},()=>[]);
for(let b=2;b*2<R;b++)for(let c=2;c*b<=R+1;c++){
   for(let q of [c*b-1,c*b+1]){
      if(q<L||q>R||2*b>=q)continue;
      if(G[q].at(-1)!==b)G[q].push(b);
   }
}
function up(a,b){
   let t=Math.trunc((a+b-1)/b);
   assert.ok(Number.isSafeInteger(a+b-1)&&(t-1)*b<a&&t*b>=a);
   return t;
}
const inverse=(b,q)=>{
   let u=1,v=0,a=b,d=q;
   while(d){const n=Math.trunc(a/d);[a,d]=[d,a-n*d];[u,v]=[v,u-n*v]}
   u=(u+q)%q;assert.equal(u*b%q,1);return u;
}
let total=0,worst={value:0},otherTerms=0,smallTerms=0;
for(let q=L;q<=R;q++){
 let m=Math.floor(Math.sqrt(2.02*q));while(50*m*(m+1)>101*q)m--;
 assert.ok(50*m*(m+1)<=101*q&&50*(m+1)*(m+2)>101*q);
 const V=new Map(G[q].map(b=>[b,inverse(b,q)]));
 for(const y of G[q]){
   if(y*2===q-1)continue;
   let odd=y,P=2;while(odd%2===0){odd/=2;P*=2}
   if(odd===1)continue;
   P--;
   assert.ok(odd>=3&&P<y);
   let f=up(P*T,y)+up((Math.floor(101*q/100)-P-y)*T,y*(q-1));
   if(sharp)f+=up((43*q+1250*(m-1))*T,500*(q-y))+up(5*(m-1)*T,4*q);
   else f+=up((q+150*(m-1))*T,50*(q-y))+up(3*(m-1)*T,2*q);
   if(relax)f+=up(q*T,500*(q-y));
   for(const b of G[q]){
     if(b===y||b>=2*y||b<y&&((b&(b-1))||y%b===0))continue;
     const d=V.get(b)*y%q;
     const r=Math.min(d,q-d);
     if(b<y){f+=up(T,r);smallTerms++}
     else{
       const extra=b*(r);
       if(extra<y*(q-1)){
         f+=up((y*(q-1)-extra)*T,r*y*(q-1));otherTerms++;
       }
     }
   }
   total++;
   if(f>worst.value)worst={q,y,value:f};
   assert.ok(f<(sharp?T-33*T/1000:relax?T-T/1000:T));
 }
}
console.log(JSON.stringify({L,R,total,worst,scale:T,smallTerms,otherTerms},null,2));
