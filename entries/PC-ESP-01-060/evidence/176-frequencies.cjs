'use strict';
// Outward arithmetic for the two-frequency estimates. Unit of the output is 10^-12.
const assert=require('node:assert/strict');
const S=10n**12n;
const ceil=(a,b)=>(a+b-1n)/b;
const up=(a,b)=>ceil(S*BigInt(a),BigInt(b));
function sqrtUp(n,d){
 let lo=0n,hi=S;
 while(hi-lo>1n){
    let m=(lo+hi)/2n;
    if(m*m*BigInt(d)>=BigInt(n)*S*S)hi=m;else lo=m
 }
 return hi;
}
const err=(q,large)=>ceil(19n*sqrtUp(large?771:2,large?768*q:q),5n);
const P=27n,cost=up(27,100);
const extra=up(2,9)-27n*765n*S/(200n*768n);
for(let d of [5,7,9])assert.ok(400*768<3*d*27*(768-d));
assert.ok(800<27*33);
const rows=[];
for(const [q,F] of [[4096,6],[8192,8],[131072,17]]){
 const first=ceil(2n*(8n*P*BigInt(F)+2500n)*S,8n*(768n*P-200n));
 const half=ceil(4n*(3n*P*BigInt(F)+856n)*S,3n*(768n*3n*P-800n));
 const A=cost+S/2n+first+half;
 const plain=A+err(q,false);
 const exceptional=A+extra+err(q,true);
 assert.ok(plain<S&&exceptional<S);
 rows.push({q,F,first,half,plain,exceptional});
}
const successors=[];
for(let [q,F] of [[4096,6],[8192,8],[1048576,17]]){
  const eps=ceil(5n*sqrtUp(2,q),4n);
  // price=3/25, 5/price=125/3; large alpha loses the priced prefix and the tail.
  const bound=v=>up(3,25)+up(3,4)+up(2*(3*F+125),3*v-50)+eps;
  const small=bound(1024),large=bound(768)-S/64n-122n*3n*S/(25n*1024n);
  assert.ok(small<S&&large<S);
  successors.push({q,F,small,large});
}
let H=0n;
for(let j=1;j<=1449;j++){
 H+=up(1,j);
 if(j===128)assert.ok(H<6n*S);
}
assert.ok(H<8n*S && 1449**2>=2*1048576);
console.log(JSON.stringify({scale:S,rows,successors},(k,v)=>typeof v==='bigint'?v.toString():v,2));
