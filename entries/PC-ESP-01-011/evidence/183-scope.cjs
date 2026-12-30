// Diagonal obstruction for the separate base and plane estimates.
// Compute N by summing the additive energy of A intersect (A xor u).
'use strict';
const assert=require('node:assert/strict');
function energyCount(r,q){
  let total=0n;
  for(let u=0;u<q;u++){
    const f=Array.from({length:q},(_,x)=>(x<r&&(x^u)<r)?1:0);
    for(let h=1;h<q;h*=2)for(let i=0;i<q;i+=2*h)for(let j=i;j<i+h;j++){
      const a=f[j],b=f[j+h];
      f[j]=a+b;f[j+h]=a-b;
    }
    // Every transform entry is an integer of modulus <= q.
    const a=f.reduce((s,v)=>s+BigInt(v)**4n,0n);
    assert.equal(a%BigInt(q),0n);
    total+=a/BigInt(q);
  }
  return total;
}
function gcd(a,b){while(b!==0n)[a,b]=[b,a%b];return a;}
const reduced=(x,y)=>[x/gcd(x,y),y/gcd(x,y)].join('/');
function check(r,q){
  const n=energyCount(r,q),x=BigInt(r),s=BigInt(q);
  const d=5n*s,delta=s-x;
  // r^4 * G_commuting(r)
  const v=2n*s*x**4n+3n*x**5n+delta**3n*x*x+2n*delta**5n;
  assert.ok(45n*v>37n*d*x**4n&&v<d*x**4n);
  assert.ok(1000n*v>1899n*d*n);
  assert.ok(34*r>=20*q&&20*r<=17*q);
  assert.ok(3n*x**4n*100n<173n*4n*n);
  return {r,q,N:n.toString(),planeOverN:reduced(v,d*n),flatPurityOverN:reduced(3n*x**4n,4n*n)};
}
const result=[check(43,64),check(689,1024)];
assert.equal(result[0].N,'1487389');
console.log(JSON.stringify(result,null,2));
