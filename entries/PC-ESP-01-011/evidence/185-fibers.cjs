// Exhaustive 8-index arrays in a small binary label group.
// Direct enumeration + cumulative sums, independent of the large-tree counter.
'use strict';
const assert=require('node:assert/strict');
const audit={tuples:0,fiberComparisons:0,ratioComparisons:0,rectangles:0};
for(const q of [2,4]){
  const vol=q**8,table=new Int32Array(vol);
  const w=Array.from({length:8},(_,i)=>q**i);
  const digit=(idx,i)=>Math.floor(idx/w[i])%q;
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    const x=[a,b,c,a^b^c,d,a^b^d,a^c^d,b^c^d];
    table[x.reduce((s,t,i)=>s+w[i]*t,0)]++;
  }
  for(let j=0;j<8;j++)for(let idx=0;idx<vol;idx++)
    if(digit(idx,j)>0)table[idx]+=table[idx-w[j]];
  assert.equal(table[vol-1],q**4);
  for(let idx=0;idx<vol;idx++){
    audit.tuples++;
    for(let j=0;j<8;j++){
      const b=digit(idx,j),cur=table[idx];
      if(b===0)continue;
      const prev=table[idx-w[j]],prev2=b===1?0:table[idx-2*w[j]];
      assert.ok(cur-prev<=prev-prev2);audit.fiberComparisons++;
      assert.ok(cur*b<=prev*(b+1));audit.ratioComparisons++;
      for(let k=j+1;k<8;k++)if(digit(idx,k)>0){
        assert.ok(cur+table[idx-w[j]-w[k]]>=prev+table[idx-w[k]]);
        audit.rectangles++;
      }
    }
  }
}
console.log(JSON.stringify(audit,null,2));
