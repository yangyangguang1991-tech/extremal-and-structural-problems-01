'use strict';
const assert=require('node:assert/strict');
const sharp=process.argv.includes('--sharp');
const MAX=sharp?65536:16384,M=10**9;
const MIN=sharp?2048:1024;
const relax=process.argv.includes('--relax');
function up(n,d){
 const a=Math.floor((n+d-1)/d);
 assert.ok(Number.isSafeInteger(a*d)&&a*d>=n&&(a-1)*d<n);return a;
}
function divisors(n,q){
 const A=[];
 for(let i=1;i*i<=n;i++)if(n%i===0){
   if(i>1&&i*2<q)A.push(i);
   const j=n/i;if(j!==i&&j>1&&j*2<q)A.push(j)
 }
 return A;
}
const misses=[],rows=[];
let tests=0;
for(let q=MIN;q<MAX;q++){
 let t=1;while(50*(t+1)*(t+2)<=101*q)t++;
 const D=[...new Set([...divisors(q-1,q),...divisors(q+1,q)])].sort((a,b)=>a-b);
 for(const y of D){
   if((y&(y-1))===0||2*y===q-1)continue;
   let e=up(2*M,3)+up(M,100*y)+up((150*(t-1)+q)*M,50*(q-y))+up(3*(t-1)*M,2*q);
   if(relax)e+=up(2*q*M,1000*(q-y));
   if(sharp)e=up(2*M,3)+up(M,100*y)+up((1250*(t-1)+43*q)*M,500*(q-y))+up(5*(t-1)*M,4*q);
   for(const b of D){
     if(b===y)continue;
     if(b<y&&((b&(b-1))!==0||y%b===0))continue;
     const u=(q-1)%b===0?(q-1)/b:(q+1)/b;
     const m=y*u%q,r=Math.min(m,q-m);
     if(b>y&&y*u<=q/2)continue;
     assert.ok(r>=2);
     e+=up(M,r);
   }
   tests++;
   if(e>=(sharp?M-33*M/1000:relax?M-M/1000:M))misses.push({q,y,e});
   rows.push({q,y,e});
 }
}
const worst=rows.sort((a,b)=>b.e-a.e).slice(0,3);
console.log(JSON.stringify({first:MIN,last:MAX-1,tests,worst,misses},null,2));
