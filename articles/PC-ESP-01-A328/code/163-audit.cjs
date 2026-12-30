'use strict';
// Check the prime list, then reconstruct selected transposed matrices via residues.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const csv=fs.readFileSync(path.join(__dirname,'163.csv'),'utf8').trim().split(/\r?\n/).slice(1);
const sieve=new Uint8Array(5001);let ptr=0,replayed=0,newCases=0,total=0;
for(let p=2;p<=5000;p++){
 if(sieve[p])continue;
 for(let m=p*p;m<=5000;m+=p)sieve[m]=1;
 if(p===2)continue;
 const [a0,q,n,t,r]=csv[ptr++].split(',').map(Number);
 assert.equal(p,a0);assert.equal(q,p*p);assert.equal(n,(p+1)/2);
 assert.equal(r,n);assert.equal(t,Math.min(n+32,p));total+=n;
 if(p>1000&&ptr%23!==0&&p!==4999&&!process.argv.includes('--all'))continue;
 const wordCount=Math.ceil(n/32),bits=new Uint32Array(t*wordCount);
 for(let x=0;x<t;++x)bits[x*wordCount]=1;
 for(let a=1;a<n;a++){
   const P=BigInt(p),Q=Number(((BigInt(a)**(P-1n)-1n)/P)%P);
   let v=(((-a*Q)%p)+p)%p;
   const k=a>>>5,b=1<<(a%32);
   for(let x=0;x<t;x++){
      if(v>0&&v<=a)bits[x*wordCount+k]|=b;
      v+=a;if(v>=p)v-=p;
   }
 }
 // Classical Gaussian elimination without lookup tables, on the transpose.
 const offsets=Int32Array.from({length:t},(_,i)=>i*wordCount);
 for(let j=0;j<n;j++){
   const k=j>>>5,b=1<<(j%32);let i=j;
   while(i<t&&!(bits[offsets[i]+k]&b))i++;
   assert.ok(i<t,'rank loss at p='+p+', j='+j);
   const lead=offsets[i];offsets[i]=offsets[j];offsets[j]=lead;
   for(let h=j+1;h<t;h++){
      const off=offsets[h];
      if(bits[off+k]&b)for(let w=k;w<wordCount;w++)bits[off+w]^=bits[lead+w];
   }
 }
 replayed++;if(p>1000)newCases++;
}
assert.equal(ptr,csv.length);
console.log(JSON.stringify({primes:ptr,total,replayed,newCases}));