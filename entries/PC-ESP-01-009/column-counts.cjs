"use strict";
// Run with Node.js 18 or later. No files or third-party modules are needed.
// Coordinates in a pair are modulus and side length, in that order.
function count(m,n) {
  const cap=n*(n+1)/(2*m);
  if (!Number.isInteger(cap)) throw new Error("Inadmissible parameters");
  const freq=new Uint8Array(m);
  const columns=Array.from({length:n+1},()=>new Uint8Array(n));
  const survivors=Array(n+1).fill(0);
  function visit(depth){
    survivors[depth]++;
    if (depth===n) return;
    const old=columns[depth], next=columns[depth+1];
    for(let a=0;a<m;a++) {
      let j=0, r=a;
      do {
        if(freq[r]===cap) break;
        freq[r]++;
        next[j]=r;
        if (j<depth) r=(old[j]+r)%m;
        ++j;
      } while(j<=depth);
      if(j===depth+1)visit(depth+1);
      while(j>0)freq[next[--j]]--;
    }
  }
  visit(0);
  if(freq.some(Boolean))throw new Error("Incomplete rollback");
  if (BigInt(m)**BigInt(n)>BigInt(Number.MAX_SAFE_INTEGER)) throw new Error("Use longer counters");
  return survivors;
}
for (const [m,n] of [[15,5],[21,6],[14,7],[18,8]]) {
  const s=count(m,n);
  console.log(m,n,s.join(" "));
  if(s[n]!==0)throw new Error("A balanced word exists");
}
