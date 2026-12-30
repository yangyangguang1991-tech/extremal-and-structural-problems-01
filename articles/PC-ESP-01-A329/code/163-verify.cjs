'use strict';
// Binary rank of the interval columns with the all-ones column.
// Run: node 163-verify.cjs 5000 --csv
const assert=require('node:assert/strict');
function prime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
function pow(x,n,m){let a=1;while(n>0){if(n%2)a=a*x%m;n=Math.floor(n/2);x=x*x%m}return a}
function binaryRank(p,limit){
 const h=(p-1)/2,N=h+1,words=Math.ceil(limit/32),mat=new Uint32Array(words*N);
 const final=limit%32;
 for(let k=0;k<words;k++)mat[k]=0xffffffff;
 if(final)mat[words-1]=0xffffffff>>>(32-final);
 for(let a=1;a<=h;a++){
   const inv=pow(a,p-2,p);
   let t=(pow(a,p-1,p*p)-1)/p;
   assert.ok(Number.isInteger(t)&&a*inv%p===1);
   for(let i=1;i<=a;i++){
     t+=inv;if(t>=p)t-=p;
     if(t<limit)mat[a*words+(t>>>5)]|=1<<(t&31);
   }
 }
 // Treat input columns as rows. In each 8-bit block reduce against the
 // existing pivots in one lookup. Rebuild the tiny cache after a new pivot.
 let ids=Int32Array.from({length:N},(_,i)=>i),rank=0;
 const cache=new Uint32Array(words*256),piv=new Int32Array(8);
 const stored=new Int32Array(256);
 let generation=0;
 for(let t=0;t<limit&&rank<N;t+=8){
   const k0=t>>>5,shift=t&31;
   piv.fill(-1);generation++;
   for(let i=rank;i<N;i++){
     let start=ids[i]*words;
     let value=(mat[start+k0]>>>shift)&255;
     if(!value)continue;
     let ref=value*words;
     if(stored[value]!==generation){
       stored[value]=generation;
       cache.fill(0,ref+k0,ref+words);
       let v=value;
       while(v){
         const j=31-Math.clz32(v&-v);
         if(piv[j]===-1)break;
         let off=piv[j];
         for(let k=k0;k<words;k++)cache[ref+k]^=mat[off+k];
         v^=(mat[off+k0]>>>shift)&255;
       }
     }
     for(let k=k0;k<words;k++)mat[start+k]^=cache[ref+k];
     let r=(mat[start+k0]>>>shift)&255;
     if(r){
        const j=31-Math.clz32(r&-r);assert.equal(piv[j],-1);
        piv[j]=start;generation++;
        const tmp=ids[i];ids[i]=ids[rank];ids[rank]=tmp;rank++;
     }
   }
 }
 return rank;
}
const maximum=Number(process.argv[2]||5000);
assert.ok(Number.isInteger(maximum)&&maximum>=3&&maximum<=9000&&maximum**4<Number.MAX_SAFE_INTEGER);
const csv=process.argv.includes('--csv');
let good=0,cols=0,extra=0,bad=[],last=0;
if(csv)console.log('p,q,columns,coordinates,rank');
for(let p=3;p<=maximum;p+=2)if(prime(p)){
 const n=(p+1)/2;let lim=Math.min(p,n+32),r=binaryRank(p,lim);
 if(r<n&&lim<p){extra++;lim=p;r=binaryRank(p,lim)}
 if(csv)console.log([p,p*p,n,lim,r].join(','));
 if(r<n)bad.push([p,n-r]);else {good++;cols+=n;last=p}
}
console.error(JSON.stringify({maximum,good,cols,extra,bad,last}));