// Additional exact small examples. No empirical input is used in 183-check.cjs.
'use strict';
const assert=require('node:assert/strict');
const parity=Array.from({length:65536},(_,i)=>i.toString(2).split("1").length%2===0?1:0);
function energy(mask,power){
  let total=0;
  for(let r=0;r<16;r++){
    let t=0;
    for(let j=0;j<16;j++)if((mask>>j)&1)t+=parity[j&r]?-1:1;
    total+=t**power;
  }
  return total;
}
const stats={sets:0,noncommuting:0,commuting:0,clamp:0};
for(let mask=1;mask<65536;mask++){
  const r=mask.toString(2).split('1').length-1;
  for(const k of [4,6]){
    const value=energy(mask,k),lex=energy((1<<r)-1,k);
    assert.ok(value<=lex);
    const s=2**Math.ceil(Math.log2(r));
    // H=16/r; E_k=(r/s)(1+((s-r)/r)^(k-1)).
    assert.ok(lex*s<=16*r*(r**(k-1)+(s-r)**(k-1)));
  }
  stats.sets++;
}
// All scaled single-qubit vectors (a,b+ic) in this box, tensored with a rank-3
// computational prefix in dimension 4. An anti-commuting pair is classified exactly.
for(let a=0;a<=14;a++)for(let b=-14;b<=14;b++)for(let c=-14;c<=14;c++){
  if(a===0&&b===0&&c===0)continue;
  const D=BigInt(a*a+b*b+c*c)**2n;
  const values=[D,...[2*a*b,2*a*c,a*a-b*b-c*c].map(x=>BigInt(x)**2n)];
  assert.equal(values.reduce((s,x)=>s+x,0n),2n*D);
  const non=values.slice(1).filter(y=>5n*y>2n*D).length>=2;
  const fourth=values.reduce((s,x)=>s+x*x,0n);
  if(non){
    stats.noncommuting++;
    assert.ok(45n*fourth<=37n*2n*D**2n);
  }else stats.commuting++;
  // For the rank-3 prefix the nonzero normalized Pauli means have moduli 1,1/3,1/3,1/3.
  // For r=3, E4=7/9 and E6=61/81, giving 2/5 + E4/5 + 2 E6/5 = 347/405.
  const ratioN=3n*fourth*(81n+3n),ratioD=8n*D**2n*81n;
  assert.ok(405n*ratioN<=347n*ratioD);
}
// In each slice with x_1 fixed, tabulate the other seven exact thresholds by prefix sums.
for(const L of [1,2,4]){
  const s=L+1,volume=s**7;
  let base;
  for(let a=0;a<L;a++){
    const f=new Uint16Array(volume);
    for(let b=0;b<2*L;b++)for(let c=0;c<2*L;c++)for(let d=0;d<2*L;d++){
      const labels=[b,c,a^b^c,d,a^b^d,a^c^d,b^c^d];
      const idx=labels.reduce((z,x)=>s*z+Math.max(0,x-L+1),0);
      f[idx]++;
    }
    for(let w=1;w<volume;w*=s)for(let t=w;t<volume;t++)
      if(Math.floor(t/w)%s)f[t]+=f[t-w];
    if(base)assert.deepEqual(f,base);else base=f;
  }
  stats.clamp+=volume;
}
console.log(JSON.stringify(stats,null,2));
