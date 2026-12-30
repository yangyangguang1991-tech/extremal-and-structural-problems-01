"use strict";
// Integer test of the orbit counts before division by the row sum.
const fact=[1n];for(let j=1;j<=40;j++)fact.push(fact[j-1]*BigInt(j));
const bin=(n,k)=>k<0||k>n?0n:fact[n]/(fact[k]*fact[n-k]);
const assert=x=>{if(!x)throw Error("mismatch")};
function occ(d,n){
 if(d===1)return [[n]];
 let out=[];
 for(let a=0;a<=n;a++)for(let v of occ(d-1,n-a))out.push([a,...v]);
 return out
}
const le=(a,b)=>a.every((x,i)=>x<=b[i]);
let blocks=0,checks=0;
function verify(d,m,k){
 let n=m+2*k,L=bin(m+k,k);
 const S=Array.from({length:k+1},(_,j)=>occ(d,j));
 const D=j=>bin(j+d-1,d-1);
 let totals=S.map(()=>0n);
 for(let eta of occ(d,n)){
  const O=S.map(W=>W.filter(a=>le(a,eta))),X=O[k],h=O.map((W,i)=>BigInt(W.length-(i?O[i-1].length:0)));
  const M=X.map(a=>X.map(b=>b.reduce((v,x,i)=>v*bin(eta[i]-a[i],x),1n)));
  for(let row of M)assert(row.reduce((t,z)=>t+z,0n)===L);
  for(let i=0;i<h.length;i++)totals[i]+=h[i];
  let P=M;blocks++;
  for(let l=1;l<=k+2;l++){
   const got=P.reduce((v,t,i)=>v+t[i],0n);
   const want=h.reduce((v,c,j)=>v+c*((j%2?-1n:1n)*bin(m+k-j,k-j))**BigInt(l),0n);
   assert(got===want);checks++;
   if(l<k+2)P=P.map(r=>P.map((_,j)=>r.reduce((a,v,i)=>a+v*M[i][j],0n)));
  }
 }
 for(let i=0;i<=k;i++)assert(totals[i]===D(i)*D(n-i)-D(i-1)*D(n-i+1));
}
for(let d=2;d<=4;d++)for(let m=0;m<=4;m++)for(let k=1;k<=3;k++)verify(d,m,k);
console.log({blocks,checks});
