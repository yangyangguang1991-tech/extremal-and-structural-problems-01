// Exact arithmetic in Z[sqrt(5)], pairs [a,b] represent a+b*sqrt(5).
'use strict';
const assert = require('node:assert/strict');
const weight = i => i.toString(2).replace(/0/g,'').length;
const amp = w => w===0 ? [0,-5] : w===4 ? [1,0] : w===8 ? [0,1] : [0,0];
const prod = ([a,b],[c,d]) => [a*c+5*b*d,a*d+b*c];
const add = ([a,b],[c,d]) => [a+c,b+d];
const vec = Array.from({length:512}, (_,i)=>amp(weight(i)));
assert.deepEqual(vec.map(x=>prod(x,x)).reduce(add,[0,0]),[296,0]);
const count=[0,0];
for(let mask=1;mask<512;mask++) {
  const r=weight(mask);
  if(r!==4 && r!==5)continue;
  count[r-4]++;
  const compress=(i,m)=>{
    let s=0, j=0;
    for(let b=0;b<9;b++)if((m>>b)&1)s|=((i>>b)&1)<<j++;
    return s;
  };
  const rows = Array.from({length:1<<r},()=>Array(1<<(9-r)));
  for(let x=0;x<512;x++)rows[compress(x,mask)][compress(x,511^mask)]=vec[x];
  const rho=(i,j)=>rows[i].map((u,c)=>prod(u,rows[j][c])).reduce(add,[0,0]);
  if(r===4){
    for(let i=0;i<16;i++)for(let j=0;j<16;j++){
      const expected=(weight(i)===weight(j)?10:0)+(i===0&&j===0?120:0)+(i===15&&j===15?16:0);
      assert.deepEqual(rho(i,j),[expected,0]);
    }
  }else{
    // Principal block after transpose on qubit 0. Rows 00010 and 00111.
    assert.deepEqual(rho(2,2),[4,0]);
    assert.deepEqual(rho(7,7),[4,0]);
    assert.deepEqual(rho(3,6),[6,0]);
    assert(4*4-6*6===-20);
  }
}
assert.deepEqual(count,[126,126]);
console.log("Exact checks passed: 126 four-qubit marginals, 126 five-qubit marginals. PT minor -20/296^2.");
