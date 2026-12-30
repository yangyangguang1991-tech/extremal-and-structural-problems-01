'use strict';
// Exact finite audit for the equality classification in note 188.
// Point i has location g[i]. Patterns designate equal amplitudes in sorted order.
const assert=require('node:assert/strict');
const pts=[0,1,2,3,4,5,6,7];
const all=[];
function visit(p){
  if(p.length===8){all.push(p);return;}
  for(const i of pts)if(!p.includes(i))visit([...p,i]);
}
visit([]);
assert.equal(all.length,40320);
const sets=Array.from({length:256},(_,mask)=>pts.filter(i=>mask>>i&1)).filter(W=>W.length===4);
const xor=(p,S)=>S.reduce((z,i)=>z^p[i],0);
const base=sets.filter(S=>!xor(pts,S));
const systems=new Map(),affine=[];
for(const p of all){
  const D=sets.filter(S=>!xor(p,S));
  assert.equal(D.length,14);
  const key=D.map(A=>A.join('')).join('/');
  if(!systems.has(key))systems.set(key,{D,p,n:0});
  systems.get(key).n++;
  if(pts.every(i=>pts.every(j=>(p[i]^p[j]^p[0])===p[i^j])))affine.push(p);
}
assert.equal(systems.size,30);assert.equal(affine.length,1344);
const coeffs=D=>{
  const a=new Map();
  for(const [i,j,k,l] of D)for(let x=i+1;x<=8;x++)for(let y=j+1;y<=8;y++)
   for(let z=k+1;z<=8;z++)for(let w=l+1;w<=8;w++){
      const key=[x,y,z,w].sort().join('');
      a.set(key,(a.get(key)||0)+1);
   }
  return a;
};
const ref=coeffs(base);
let polynomials=0,strictWords=0;
for(const {D,p,n} of systems.values()){
 assert.equal(n,1344);
 const trial=coeffs(D);
 for(let i=1;i<=8;i++)for(let j=i;j<=8;j++)for(let k=j;k<=8;k++)for(let l=k;l<=8;l++){
    const word=''+i+j+k+l;
    const diff=(ref.get(word)||0)-(trial.get(word)||0);
    assert(diff>=0);
    polynomials++;
    if(diff>0)strictWords++;
 }
}
const report=[];
for(let mask=0;mask<128;mask++){
  const c=[0];
  for(let i=0;i<7;i++)c.push(c[i]+(mask>>i&1));
  const hist=D=>D.map(A=>A.map(i=>c[i]).sort().join('')).sort().join('/');
  const target=hist(base);
  let yes=0;
  for(const {D,p} of systems.values()){
    const same=hist(D)===target;
    const match=affine.some(a=>pts.every(i=>c[a[p[i]]]===c[i]));
    assert.equal(same,match);
    if(same)yes++;
  }
  report.push({blocks:c.join(''),systems:yes,permutations:yes*1344});
}
const sum=report.reduce((s,r)=>s+r.systems,0);
assert.equal(report[0].systems,30);assert.equal(report[127].systems,1);
console.log(JSON.stringify({permutations:all.length,affine:affine.length,systems:systems.size,
  coefficientChecks:polynomials,strictWords,patterns:report.length,orbitTests:systems.size*report.length,
  equalSystemsAcrossPatterns:sum,equalPermutationsAcrossPatterns:sum*1344,details:report},null,2));
