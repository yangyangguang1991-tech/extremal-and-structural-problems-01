'use strict';
// Independent test by the residue inequalities. No table or input files.
const assert = require('node:assert/strict');
function quotient(a,p) {
  const P=BigInt(p), modulus=P*P;
  let y=1n;
  for (const bit of (p-1).toString(2)) {
    y=y*y%modulus;
    if(bit==='1') y=y*BigInt(a)%modulus;
  }
  assert.equal(y%P,1n);
  return Number((y-1n)/P);
}
function audit(p) {
  const n=(p+1)/2, rows=Math.min(n+32,p), words=Math.ceil(n/32);
  const A=new Uint32Array(rows*words);
  for(let t=0;t<rows;t++) A[t*words]=1;
  for(let a=1;a<n;a++) {
    const Q=quotient(a,p), bit=1<<(a%32);
    let s=(p-(a*Q)%p)%p;
    for(let y=a>>>5;y<A.length;y+=words){
      if(s>0 && s<=a) A[y]|=bit;
      s+=a;
      if(s>=p) s-=p;
    }
  }
  // Reduce incoming coordinate rows against the first existing pivot.
  // The pivot array stores offsets, not copies of matrix entries.
  const pivots=new Int32Array(n).fill(-1);
  let rank=0;
  for(let v=0;v<A.length && rank<n;v+=words) {
    let j=0;
    while(j<words) {
      const x=A[v+j];
      if(!x) { j++; continue; }
      const i=32*j+31-Math.clz32(x&-x);
      assert.ok(i<n);
      const b=pivots[i];
      if(b<0) {pivots[i]=v; rank++; break;}
      for(let k=j;k<words;k++) A[v+k]^=A[b+k];
    }
  }
  assert.equal(rank,n,'rank at prime '+p);
  return rank;
}
const sieve=new Uint8Array(9001);
let count=0,total=0,last=0;
for(let p=3;p<=9000;p+=2){
  if(sieve[p]) continue;
  for(let i=p*p;i<=9000;i+=2*p) sieve[i]=1;
  total+=audit(p);count++;last=p;
}
assert.deepEqual([count,total,last],[1116,2337452,8999]);
console.log(JSON.stringify({count,total,last}));
