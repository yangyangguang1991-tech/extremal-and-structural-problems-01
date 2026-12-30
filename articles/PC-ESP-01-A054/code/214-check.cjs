'use strict';
// Split a cube into its top bit, its bottom bit, and the common zero set
// of all intermediate affine Boolean functions.
const assert=require('node:assert/strict');
const {direct,range,sum}=require('./206-check.cjs');
const gcd=(a,b)=>b?gcd(b,a%b):a;
const parity=a=>{let b=0;while(a){b^=a&1;a>>=1;}return b;};
const masks=range(16).map(k=>range(8).reduce((m,i)=>m|((parity((k&7)&i)^(k>>3))<<i),0));
assert.equal(new Set(masks).size,16);
function byMasks(k,a,b){
 // Labels 0,1 have weights a,b. Labels 2 through 2^k+1 have weight 1.
 const ways=range(256).map(S=>BigInt(masks.filter(m=>(m&S)===0).length)**BigInt(k-1));
 for(let j=1;j<256;j*=2)for(let S=0;S<256;S++)if(!(j&S))ways[S]-=ways[S|j];
 assert(ways.every(v=>v>=0n));
 assert.equal(sum(ways),16n**BigInt(k-1));
 let num=0n;
 for(let S=0;S<256;S++)if(ways[S])for(const hi of masks)if(!(hi&~S))for(const lo of masks){
   let t=1n;
   for(let z=S&~hi;z;z&=z-1)t*=lo&(z&-z)?b:a;
   num+=ways[S]*t;
 }
 return num;
}
let small=0;
for(let k=1;k<=8;k++)for(const [a,b] of [[7n,3n],[11n,5n],[1n,1n]]){
 const v=range(2<<k).map(i=>i===0?a:i===1?b:i<(1<<k)+2?1n:0n);
 assert.equal(byMasks(k,a,b),direct(v));small++;
}
assert(17n**3n*10n**2n<16n**3n*11n**2n);
assert(1n*25n<=32n&&10n*18n>19n*8n);
const examples=[];
for(let j=3;j<=8;j++){
 const k=4*j,L=1n<<BigInt(3*j),M=1n<<BigInt(k);
 const num=byMasks(k,L,L/8n),den=(L*L+(L/8n)**2n+M)**4n;
 const g=gcd(num,den);
 assert(num>=L**8n&&num<=den);
 examples.push({j,rank:Number(M+2n),qubits:k+1,purity:(num/g)+'/'+(den/g)});
}
console.log(JSON.stringify({masks:masks.length,subsets:256,small,examples},null,2));
