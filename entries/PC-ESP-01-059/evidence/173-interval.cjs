'use strict';
const assert=require('node:assert/strict');
const K=10n**30n, M=10n**18n;
function alternating(term,n){
  // Each term is positive, the series starts with +. Stop after index n
  // (odd); one additional positive term supplies the upper endpoint.
  assert.equal(n%2,1);
  let l=0n,h=0n;
  for(let j=0;j<=n+1;j++){
    const [a,b]=term(j),t=K*a/b;
    if(j===n+1)h+=t+1n;
    else if(j%2){l-=t+1n;h-=t}
    else {l+=t;h+=t+1n}
  }
  return [l,h];
}
const atan=d=>alternating(j=>[1n,BigInt(2*j+1)*d**BigInt(2*j+1)],23);
const [a,b]=atan(5n),[c,d]=atan(239n);
const lo=16n*a-4n*d,hi=16n*b-4n*c;
assert.ok(314159265358979323846n*K<lo*10n**20n&&hi*10n**20n<314159265358979323847n*K);
function sin(p,m){
  assert.ok(p>0n&&2n*p*K<lo*m);
  let fact=1n;
  return alternating(j=>{
    if(j>0)fact*=BigInt(2*j)*BigInt(2*j+1);
    return [p**BigInt(2*j+1),fact*m**BigInt(2*j+1)]
  },15);
}
function sine(q,r){
  const v=K*BigInt(q);
  return [sin(lo*BigInt(r),v)[0],sin(hi*BigInt(r),v)[1]];
}
function w(q,r){
  const [l,h]=sine(q,1),[L,H]=sine(q,r);
  assert.ok(L>0n);
  return [M*l/H,(M*h+L-1n)/L];
}
function row(q,A,x){
   let l=0n,h=0n;
   for(const y of A)if(y!==x){
      let r=1;while(r*2<q&&r*y%q!==x&&r*y%q!==q-x)r++;
      assert.ok(r>=2&&2*r<q);
      const [L,H]=w(q,r);l+=L;h+=H;
   }
   return [l,h];
}
function minimum(q,A){
  const rows=A.map(x=>[x,...row(q,A,x)]);
  const lb=rows.reduce((a,b)=>a[1]<=b[1]?a:b);
  const ub=rows.reduce((a,b)=>a[2]<=b[2]?a:b);
  return {q,A,row:ub[0],lower:lb[1].toString(),upper:ub[2].toString()};
}
const exceptional=[[1,2,3,4],[1,2,3,5]].map(A=>minimum(11,A));
const T=[3,4,5].map(r=>w(11,r)).reduce(([a,b],[c,d])=>[a+c,b+d]);
for(const x of exceptional){
   assert.deepEqual([BigInt(x.lower),BigInt(x.upper)],T);
   assert.ok(T[0]>967136742208932n*1000n&&T[1]<967136742208933n*1000n);
}
const smallPlus=[9,17].map(q=>minimum(q,q===9?[1,2,4]:[1,2,4,8]));
assert.ok(smallPlus.every(x=>BigInt(x.upper)<967n*M/1000n));
if(require.main===module)console.log(JSON.stringify({scale:String(M),exceptional,smallPlus},null,2));
module.exports={M,minimum,exceptional,smallPlus};
