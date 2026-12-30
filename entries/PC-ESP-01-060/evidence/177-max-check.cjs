'use strict';
// Integer upper bounds on every cell. No evaluation code from the floating generator is used.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const D=1009008000, N=BigInt(D), Z=1000n*N, S=10n**18n;
const upper=(a,b)=>(a+b-1n)/b;
const gcd=(a,b)=>b===0?a:gcd(b,a%b);
const certificate=JSON.parse(fs.readFileSync(path.join(__dirname,'177-max.json'),'utf8'));
assert.equal(certificate.length,2);
const weights=[];
let remaining=287n*S/100n;
for(let m=1n;remaining>0n;m++)if(m%3n!==0n){
  const v=upper(S,m);
  weights.push([m,m>=64n||v>remaining?remaining:v]);
  if(m>=64n)break;
  remaining-=S/m;
}
// For each candidate r inspect all cells on both sides of each integer k.
// Each r may produce only one y, irrespective of folds.
function topThree(L,H){
  let left=3,cost=0n;
  for(let r=10;left&&r<=2000;r++)if(r%3){
     for(let k=Math.floor(r*L/D);k<=Math.floor(r*H/D)+1;k++){
        const a=r*L-k*D,b=r*H-k*D;
        if((b>D/6&&a<D/2&&a+L<2*D/3)||(-a>D/6&&-b<D/2&&-b+L<2*D/3)){
            cost+=upper(S,BigInt(r));left--;break
        }
     }
  }
  return cost+upper(S*BigInt(left),2001n)
}
function verify(data,sink){
 let L=sink?D/6:D/4000;
 assert.equal(data.mode,sink?'sink':'four');
 assert.equal(data.cut,L);
 let gap=S,worst,stronger=0;
 for(const cell of data.cs){
   assert.ok(Array.isArray(cell)&&cell.length===3&&cell.every(Number.isSafeInteger));
   const [H,p,R]=cell;
   assert.ok(H>L&&H<=(sink?D/2:D/6)&&p>=3&&p<=3000&&R>=4&&R<=32768);
   const l=BigInt(L),u=BigInt(H),w=BigInt(p);
   let c=upper(w*S*((sink?N/2n:N)-l),Z);
   if(sink)c+=topThree(L,H);
   else for(const d of [5n,7n,11n]){
       for(let r=d;2n*r*l<=N&&w*r*r*l<Z;r*=2n)
         c+=upper(S*(Z-w*r*r*l),r*Z)
   }
   for(let b=4;b<=R;b++)if(b%3){
      for(let h=Math.max(1,Math.floor(b*L/D));h<=Math.floor(b*H/D)+1;h++){
          const z=Math.max(0,h*D-b*H,b*L-h*D);
          if(2*z>D||gcd(b,h)!==1)continue;
          const B=BigInt(b),delta=BigInt(z);
          if(w*B*delta>=Z)continue;
          for(const [m,weight] of weights){
             const beta=m*delta,t=w*m*B*beta;
             if(2n*beta>N||t>=Z)break;
             if(sink&&(6n*beta>N||2n*(beta+l)>=N))break;
             c+=upper(weight*(Z-t),B*Z)
          }
      }
   }
   let den=BigInt(R+1)*w*u,alt=N*w-2000n*u;
   if(den<alt)den=alt;
   c+=upper(2n*S*(287n*w+500000n)*u,100n*den);
   const near=7*L>=D-10000&&7*H<=D+10000;
   const threshold=near?999n:985n;
   if(near)stronger++;
   const diff=S*threshold/1000n-c;
   assert.ok(diff>0n,JSON.stringify({L,H,p,R,c:String(c),target:Number(threshold)}));
   if(diff<gap){gap=diff;worst={L,H,p,R,upper:String(c),target:Number(threshold)}}
   L=H
 }
 assert.equal(L,sink?D/2:D/6);
 return {mode:data.mode,cells:data.cs.length,nearSeventh:stronger,gap:String(gap),worst}
}
const tests=certificate.map((d,i)=>verify(d,i===1));
console.log(JSON.stringify({scale:String(S),tests,total:tests[0].cells+tests[1].cells},null,2));
