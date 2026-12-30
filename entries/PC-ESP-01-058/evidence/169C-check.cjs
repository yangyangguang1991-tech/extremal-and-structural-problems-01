'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const assert=require('node:assert/strict');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8').replace(/^\uFEFF/,'');
const src=read('169C-audit.cjs'),end=src.indexOf('const groups=');
assert.ok(end>0);
// Rebuild the actual list used by the audit, without rerunning the search.
const {words,multiplicity}=vm.runInNewContext(src.slice(0,end)+'\n;({words,multiplicity})',{require});
const seen=new Set(),num=Array(16).fill(0),rotations=Array(16).fill(0);
for(const [prod,list] of words)for(const key of list){
  let s='',x=key,p=1;
  while(x>1){const a=2+x%3;s+=a;p*=a;x=Math.floor(x/3)}
  assert.equal(x,1);assert.equal(p,prod);assert.ok(s.length>=3&&s.length<=15);
  assert.ok(!(s+s).includes('22'));
  const period=(s+s).indexOf(s,1);
  for(let i=1;i<s.length;i++)assert.ok(s<=s.slice(i)+s.slice(0,i));
  assert.ok(!seen.has(key));seen.add(key);num[s.length]++;
  rotations[s.length]+=period;
}
assert.deepEqual(rotations,Array.from(multiplicity));
for(let n=3;n<=15;n++){
  // Trace of [[0,2],[1,2]]^n, via the characteristic polynomial.
  let a=2,b=2;for(let i=2;i<=n;i++)[a,b]=[b,2*a+2*b];
  assert.equal(rotations[n],b);
}
const audit=JSON.parse(read('169C-audit.json'));
assert.deepEqual(rotations,audit.multiplicity);
assert.equal(seen.size,audit.counts.words);
for(const k of ['cycles','visits','filled','checks'])
  assert.equal(audit.rows.reduce((s,r)=>s+r[k],0),audit.counts[k]);
const hist={},remaining=[];
for(const {q,P} of audit.exceptions){
  const norm=x=>Math.min(x%q,q-x%q);
  const A=P.map(norm),S=new Set(A);
  assert.equal(A.length,S.size);
  let cycle=0;
  for(const a of A){
    let b=a;
    for(let j=1;j<=A.length;j++){
      b=norm(b*2);
      if(!S.has(b))break;
      if(b===a){cycle=j;break}
    }
    if(cycle)break;
  }
  if(!cycle)remaining.push({q,P});
  const type=P.reduce((s,x)=>s+x,0)%q?'proper':'full';
  const key=[q,P.length,cycle,type].join('/');
  hist[key]=(hist[key]||0)+1;
}
console.log(JSON.stringify({words:seen.size,num,rotations,exceptions:audit.exceptions.length,hist,remaining},null,2));
if(remaining.length)process.exitCode=1;
