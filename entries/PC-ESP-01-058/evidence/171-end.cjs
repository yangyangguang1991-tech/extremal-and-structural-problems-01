'use strict';
const fs=require('node:fs'),path=require('node:path'),a=require('node:assert/strict');
function read(name){return fs.readFileSync(path.join(__dirname,name),'utf8').trim().split(/\r?\n/).map(JSON.parse)}
function inverse(q,x){let b=q,c=x,z=0,u=1;while(c){let n=Math.floor(b/c);[b,c]=[c,b-n*c];[z,u]=[u,z-n*u]}a.equal(b,1);return (z+q)%q}
function examine(q,X,inv){
  const A=inv?X.map(x=>inverse(q,x)):X;
  let dp=new Uint32Array(q),to=new Uint32Array(q),H=0;dp[0]=1;
  for(let x of A){
    H=(H+x)%q;
    for(let r=0;r<q;r++)to[r]=dp[r]+dp[(q+r-x)%q];
    [dp,to]=[to,dp];
  }
  a.equal(dp.reduce((s,x)=>s+x,0),2**A.length);
  return dp.some((n,i)=>n===1||(inv&&n===2&&2*i%q===H));
}
const byQ={},proof=[],counts={sets:0,directPass:0,inversePass:0};
for(let f of process.argv.slice(2)){
 for(let row of read(f)){
   const q=row.q;
   if(!row.hits.length)continue;
   for(const X of row.hits){
     a.equal(new Set(X).size,X.length);a.ok(X.every(x=>x>0&&x*2<q));
     counts.sets++;
     const F=examine(q,X,false),B=examine(q,X,true);
     counts.directPass+=Number(F);counts.inversePass+=Number(B);byQ[q]=(byQ[q]||0)+1;
     if(F||B)proof.push({q,X,F,B});
   }
 }
}
console.log(JSON.stringify({counts,byQ,remaining:proof},null,2));
