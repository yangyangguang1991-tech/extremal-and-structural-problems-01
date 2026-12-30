'use strict';
// Directly enumerate every budget-admissible subset, without row-based pruning.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const series=f=>fs.readFileSync(path.join(__dirname,'180-'+f+'.jsonl'),'utf8').trim().split(/\r?\n/).map(t=>JSON.parse(t));
const single=new Map([...series('one'),...series('rest')].map(t=>[t.q,t.hits]));
const joint=new Map(series('four').map(t=>[t.q,t.hits]));
const Q=80,scale=100000000n,D=64n,ceil=(a,b)=>(a+b-1n)/b;
const gcd=(a,b)=>b?gcd(b,a%b):a;
let checked=0,count=0,total=0,jcount=0;
function test(q){
 const n=BigInt(q),eligible=gcd(q,6)===1;
 const A=Array.from({length:Math.floor((q-1)/2)},(_,k)=>k+1).filter(x=>gcd(x,q)===1);
 const base=r=>ceil(scale,r)+ceil(5n*scale*r,2n*n*n);
 function coeff(signed) {
   const r=BigInt(Math.abs(signed));
   let ra=Number(ceil(3n*n*n*scale,r*(3n*n*n-5n*r*r)));
   if(!eligible)return [ra];
   const u=base(r),v=2n*base(4n*r<n?2n*r:n-2n*r),z=u>v?v:u;
   const j=signed>0?ceil(v+ceil(z*z,2n*v),3n):ceil(2n*u+v,3n);
   let a=[0n],e=0n;
   for(let t=1n;t<=4n;t++){
      const m=((BigInt(signed)*t)%(2n*n)+2n*n)%(2n*n);
      const w=m%n,d=2n*w<n?w:n-w,sign=m<n?1n:-1n;
      a.push(sign*t*(5n-t)*(scale/d));e+=t*(5n-t)*(1n+ceil(5n*scale*d,2n*n*n));
   }
   const abs=x=>x>0n?x:-x;
   e+=ceil(4n*abs(a[2])+24n*abs(a[3])+80n*abs(a[4]),8n*D*D);
   let peak=0n;
   for(let i= -D;i<=D;i++){
      let prev=1n,cur=i,score=0n;
      for(let t=1;t<=4;t++){
        score-=a[t]*cur*D**BigInt(4-t);
        [prev,cur]=[cur,2n*i*cur-D*D*prev]
      }
      if(score>peak)peak=score;
   }
   return [ra,Number(u),Number(j),Number(ceil(e+ceil(peak,D**4n),10n))];
 }
 const weights=new Map();
 for(let r of A)if(r>1){weights.set(r,coeff(r));weights.set(-r,coeff(-r))}
 const table=A.map(x=>A.map(y=>{
     if(x===y)return null;
     let t=2;
     while(t<q&&x*t%q!==y)t++;
     assert(t<q);return weights.get(2*t>q?t-q:t);
 }));
 const p=[],aHits=[],bHits=[];
 function visit(start,room){
   if(p.length>=3){
      checked++;
      let first=true,second=eligible;
      for(const i of p){
        let row=[0,0,0,0];
        for(const j of p)if(i!==j){
           const values=table[i][j];
           for(let k=0;k<values.length;k++)row[k]+=values[k]
        }
        if(row[0]<100000000)first=false;
        if(row[1]<100000000||row[2]<100000000||row[3]<100000000)second=false;
        if(!first&&!second)break;
      }
      if(first)aHits.push(p.map(i=>A[i]));
      if(second)bHits.push(p.map(i=>A[i]));
   }
   for(let i=start;i<A.length&&A[i]<=room;i++){p.push(i);visit(i+1,room-A[i]);p.pop()}
 }
 visit(0,q-1);
 const canon=h=>h.map(x=>x.join(',')).sort();
 assert.deepEqual(canon(aHits),canon(single.get(q)));
 if(eligible){assert.deepEqual(canon(bHits),canon(joint.get(q)));jcount++}
 count++;total+=aHits.length;
}
for(let k=7;k<=Q;k++)test(k);
console.log(JSON.stringify({through:Q,count,jcount,subsets:checked,sets:total},null,2));
