'use strict';
// Verify the uniform bound on the three-pair purity ratio, including every
// coefficient of the two-variable comparison after the exact gap extraction.
const assert=require('node:assert/strict');
const {verify}=require('./192-check.cjs');
const gcd=(x,y)=>y?gcd(y,x%y):x;
const bin=[[1n]];
for(let n=1;n<=289;n++)bin.push(Array.from({length:n+1},(_,i)=>(bin[n-1][i]||0n)+(bin[n-1][i-1]||0n)));
const get=(n,i)=>bin[n][i]||0n;
const results=[];
for(const L of [true,false]){
 const key=L?'L':'R',file='193-'+key+'.json';
 const xyz=L?[[1,1,2],[0,1,1],[0,0,1]]:[[1,1,2],[1,1,1],[1,0,1]];
 const lift=L?[1,2,1]:[0,0,0],labels=['0167',...(L?[]:['0356']),'0246','0145','0123'];
 let common=1n;const gap=[];
 const onGap=(ix,n,d)=>{
    assert.equal(ix[0],0);
    const g=gcd(n,d);n/=g;d/=g;
    common*=d/gcd(common,d);
    gap.push([ix[1],ix[2],n,d]);
 };
 const pass=verify({xyz,swap:!L,lift,labels,file,allow:true,onGap});
 assert.equal(gap.length,L?53:44);
 assert.equal(gap.length,pass.gaps);
 const r=256;
 const cost=gap.map(([j,k,n,d])=>[j,k,6n*n*(common/d)]);
 const p=[0,4,8],w=i=>i===4?14n:1n,terms=[];
 for(const i of p)for(const j of p)for(const k of p)
   terms.push([r+lift[1]+i+j,r+lift[2]+2*i+j+k,common*w(i)*w(j)*w(k)]);
 const m=r+lift[1]+16,n=r+lift[2]+32;
 assert(cost.every(([i,j])=>i+r<=m&&j+r<=n));
 let count=0,N=0n,D=1n,worst=[];
 for(let i=0;i<=m;i++)for(let j=0;j<=n;j++){
   let den=0n,num=0n;
   for(const [a,b,c] of terms)den+=c*get(a,i)*get(b,j);
   for(const [a,b,c] of cost)num+=c*get(r,i-a)*get(r,j-b);
   assert(256n*num<den,'ratio fails at '+key+'/'+i+'/'+j);
   count++;
   if(num*D>N*den){N=num;D=den;worst=[i,j];}
 }
 const g=gcd(N,D);
 results.push({key,sha256:pass.sha256,positive:gap.length,common:String(common),rows:count,worst,
   maxNumerator:String(N/g),maxDenominator:String(D/g)});
}
console.log(JSON.stringify({factor:'257/256',results},null,2));
