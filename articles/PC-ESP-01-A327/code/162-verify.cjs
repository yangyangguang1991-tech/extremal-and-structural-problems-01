'use strict';
// Verify the prime-square criterion of 162 for each odd prime up to 1000.
// No external dependencies. Ranks are over finite fields of prime order L.
const assert=require('node:assert/strict');
function prime(n){if(n<2||!Number.isSafeInteger(n))return false;
 for(let i=2;i*i<=n;++i)if(n%i===0)return false;return true}
function pow(x,n,m){let r=1;while(n>0){if(n%2)r=r*x%m;x=x*x%m;n=Math.floor(n/2)}return r}
function test(p,L){
 assert.ok(prime(L)&&(L-1)%p===0&&L<45000);
 let z=1;for(let h=2;z===1&&h<L;++h)z=pow(h,(L-1)/p,L);
 assert.ok(z!==1&&pow(z,p,L)===1);
 const N=(p-1)/2, A=[], C=[];
 for(let a=1;a<=N;++a){
   const Q=(pow(a,p-1,p*p)-1)/p;assert.ok(Number.isInteger(Q));
   // Check Fermat quotient using the defining product modulo p^2 in BigInt.
   assert.equal(BigInt(a)**BigInt(p-1)%BigInt(p*p),BigInt(Q*p+1));
   C.push(Q);A.push(p-pow(a,p-2,p));
 }
 let Z=Array.from({length:p},(_,i)=>pow(z,i,L));
 let D=Z.map(u=>pow(u-1,L-2,L));
 const rows=new Array(N);
 let rank=0,s=0;
 for(s=1;s<p&&rank<N;s++){
   let v=new Uint32Array(N);
   for(let j=0;j<N;j++)v[j]=Z[s*C[j]%p]*D[s*A[j]%p]%L;
   for(let j=0;j<N;j++)if(v[j]){
     if(!rows[j]){
       let w=pow(v[j],L-2,L);
       for(let k=j;k<N;k++)v[k]=v[k]*w%L;
       assert.equal(v[j],1);rows[j]=v;rank++;break;
     }
     let w=L-v[j],r=rows[j];
     for(let k=j;k<N;k++)v[k]=(v[k]+w*r[k])%L;
     assert.equal(v[j],0);
   }
 }
 return {z,rank,s:s-1};
}
let total=0,extra=0,largest=0,cols=0,types=[0,0,0,0];
console.log('p,q,type,L,z,rank,used_rows,attempts');
for(let p=3;p<=1000;p+=2)if(prime(p)){
 let n=p-1,typ=(n&(n-1))===0?1:prime(n/2)?2:prime(n/4)?3:0;
 let L=1,attempts=0,r;
 do{
    do{L+=2*p}while(!prime(L));
    assert.ok(++attempts<=12);r=test(p,L);
 }while(r.rank!==n/2);
 total++;types[typ]++;extra+=attempts-1;largest=Math.max(largest,L);cols+=r.rank;
 console.log([p,p*p,typ,L,r.z,r.rank,r.s,attempts].join(','));
}
console.error(JSON.stringify({total,types,extra,largest,cols}));
