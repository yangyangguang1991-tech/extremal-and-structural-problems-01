"use strict";
// Enumerate labelled top rows. The search extends the right diagonal.
const assert = require("node:assert/strict");
function enumerate(m,n) {
  const t=n*(n+1)/(2*m);
  assert(Number.isInteger(t));
  const freq=new Int16Array(m);
  const rows=Array.from({length:n+1},(_,k)=>new Int16Array(k));
  const word=new Int16Array(n);
  const levels=Array.from({length:n+1},()=>[0,0]);
  const histogram=Array(m).fill(0);
  let first=null;
  function step(k,cost) {
    ++levels[k][cost];
    if(k===n) {
      if(cost===1) {
        const hi=freq.indexOf(t+1), lo=freq.indexOf(t-1);
        assert(hi>=0 && lo>=0);
        ++histogram[(hi-lo+m)%m];
        if(first===null) first=Array.from(word);
      }
      return;
    }
    const prev=rows[k], now=rows[k+1];
    for(let i=0;i<m;++i) {
      let s=cost,x=i,j=0;
      word[k]=i;
      for(;;) {
        now[j]=x;
        if(freq[x]++>=t) ++s;
        ++j;
        if(s>1 || j>k) break;
        x=(x+prev[j-1])%m;
      }
      if(s<=1) step(k+1,s);
      while(j) --freq[now[--j]];
    }
  }
  step(0,0);
  assert(freq.every(x=>x===0));
  assert(n*m**n < Number.MAX_SAFE_INTEGER);
  assert(histogram.reduce((a,b)=>a+b,0)===levels[n][1]);
  return {m,n,t,levels,histogram,first};
}
for(const [m,n] of [[15,5],[21,6],[14,7],[18,8]]) {
  console.log(JSON.stringify(enumerate(m,n)));
}
