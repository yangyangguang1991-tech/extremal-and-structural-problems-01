'use strict';
// The inputs are consecutive right endpoints, integer prices in thousandths,
// and denominator limits. No compiler output or floating-point scores are inputs.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'178-cover.json'),'utf8'));
const D=960000000,N=BigInt(D),S=10n**18n,Z=1000n*N;
const up=(x,y)=>(x+y-1n)/y;
const gcd=(u,v)=>v?gcd(v,u%v):u;
const spec=[
 // type, number of available columns, start, end, budget before paying x, cap on y, 100F
 ['sink',3,D/6,D/2,2*D/3,D/6,269],
 ['sink',2,D/6,D/2,5*D/6,D/6,240],
 ['sink',1,D/6,D/2,D,D/6,200],
 ['other',3,D/6,67*D/192,67*D/192,D/6,269],
 ['other',2,D/6,D/2,33*D/64,D/6,240],
 ['small',2,D/10000,D/6,D,D/2,240]
];
// Range of the triangular distance to the nearest multiple of D.
function large(L,H,lo,hi) {
 for(let r=4;r<=256;r++)if(r%3!==0){
   let u=r*L,v=r*H;
   const distance=x=>Math.min(x%D,D-x%D);
   let a=Math.min(distance(u),distance(v)),b=Math.max(distance(u),distance(v));
   if(Math.ceil(u/D)<=Math.floor(v/D))a=0;
   if(Math.ceil((u-D/2)/D)<=Math.floor((v-D/2)/D))b=D/2;
   if(b>=lo&&a<=hi)return up(S,BigInt(r))
 }
 return up(S,257n)
}
function test(row,i){
 const [mode,K,start,end,available,cap,fc]=spec[i];
 assert.equal(row.mode,mode);assert.equal(row.K,K);
 let L=start,peak=0n,worst,deep=0,centres=0;
 for(const cell of row.cs){
   assert.ok(Array.isArray(cell)&&cell.length===3&&cell.every(Number.isSafeInteger));
   const [H,p,R]=cell;
   assert.ok(H>L&&H<=end&&5<=p&&p<=5000&&4<=R&&R<=32768);
   const l=BigInt(L),h=BigInt(H),w=BigInt(p),bal=BigInt(available)-l;
   let c=up(S*w*bal,Z);
   if(mode==='sink'){
     if(K>1)c+=up(S,17n);
     if(K>2)c+=up(S,19n)
   }else if(mode==='other'){
      c+=large(L,H,31*D/64,D/2);
      if(K===3)c+=large(L,H,D/6,33*D/64-L)
   }else{
      for(const start of [4n,5n])for(let r=start;2n*r*l<=N;r*=2n){
         const num=Z-w*r*r*l;
         if(num<=0n)break;
         c+=up(S*num,r*Z)
      }
   }
   for(let b=2;b<=R;b++)if(b%3){
     const u=b*L,v=b*H;
     for(let k=Math.max(1,Math.floor(u/D));k<=Math.floor(v/D)+1;k++){
       const z=Math.max(0,k*D-v,u-k*D);
       if(z>cap||z>available-L||gcd(b,k)!==1)continue;
       const delta=BigInt(z),den=BigInt(b);
       if(w*den*delta>=Z)continue;
       for(let j=0;j<K;j++){
          let m=[1n,5n,7n][j];if(den*m===2n)m=2n;
          if(!z){c+=up(2n*S,den*m);centres++;continue}
          for(;m*delta<=BigInt(cap)&&m*delta<=bal;m*=2n){
              const margin=Z-w*den*m*m*delta;
              if(margin<=0n)break;
              c+=up(S*margin,Z*m*den)
          }
       }
     }
   }
   const den1=BigInt(R+1)*w*h,den2=N*w-2000n*h;
   c+=up(2n*S*(BigInt(fc)*w+500000n)*h,100n*(den1>den2?den1:den2));
   assert.ok(1000n*c<985n*S,JSON.stringify({mode,K,L,H,p,R,score:c.toString()}));
   if(c>peak){peak=c;worst=[L,H,p,R]}
   if(R>deep)deep=R;
   L=H
 }
 assert.equal(L,end);
 return {mode,K,count:row.cs.length,highest:String(peak),worst,largestCutoff:deep,centreColumns:centres}
}
assert.equal(data.length,spec.length);
const tiny=up(94n*S,100n)+up(2n*637n*S,5n*9950n);
assert.ok(tiny<966n*S/1000n);
const tables=data.map(test);
console.log(JSON.stringify({scale:String(S),D,tiny:String(tiny),tables,total:tables.reduce((s,t)=>s+t.count,0)},null,2));
