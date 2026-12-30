// Flat-spectrum verifier. All ranks and counts are BigInts.
'use strict';
const assert=require('node:assert/strict');
function diagonal(r){
  assert.ok(r>=1n);
  let a=0n,b=0n,c=0n,d=0n,e=1n; // sizes 0,1,2,4,8 of the tight set
  for(const s of (r-1n).toString(2)){
    if(s==='0') [a,b,c,d,e]=[16n*a,8n*b,4n*c,2n*d,e];
    else [a,b,c,d,e]=[16n*a+8n*b+4n*c+2n*d+e,8n*b+8n*c,4n*c+12n*d,2n*d+14n*e,e];
  }
  return a+b+c+d+e;
}
for(let r=1;r<=32;r++){
  let n=0;
  for(let i=0;i<r;i++)for(let j=0;j<r;j++)
  for(let k=0;k<r;k++)for(let l=0;l<r;l++)
    if((i^j^k)<r&&(i^j^l)<r&&(i^k^l)<r&&(j^k^l)<r)n++;
  assert.equal(diagonal(BigInt(r)),BigInt(n));
}
assert.equal(diagonal(43n),1487389n);
assert.equal(diagonal(689n),98069196193n);
assert.equal(diagonal(179844069n),455008928643454880630089019579769n);
const stat={factor:'4311/2500',splits:0,leaves:0,depth:0,plateau:0,edge:0,brute:32};
function walk(p,a,b,depth){
  assert.ok(a>=p&&b<=2n*p&&a+1n===b);
  assert.ok(depth<=48);
  stat.depth=Math.max(stat.depth,depth);
  // F <= max(p/a,b/(2p)); t = max(1/2,(2F-1)^2).
  const [f,h]=2n*p*p>=a*b?[p,a]:[b,2n*p];
  const j=(2n*f-h)**2n,k=h*h;
  const [s,t]=2n*j<=k?[1n,2n]:[j,k];
  // pi <= 1-(s/t)*(1-s/t); pi_CB >= diagonal(a)/b^4.
  if(2500n*(t*t-s*(t-s))*b**4n<=4311n*t*t*diagonal(a)){
    stat.leaves++;
    if(2n*j<=k)stat.plateau++;else stat.edge++;
    return;
  }
  stat.splits++;
  walk(2n*p,2n*a,a+b,depth+1);
  walk(2n*p,a+b,2n*b,depth+1);
}
walk(1n,1n,2n,0);
assert.equal(stat.splits+1,stat.leaves);
console.log(JSON.stringify(stat,null,2));
