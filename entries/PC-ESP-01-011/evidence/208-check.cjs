'use strict';
// Equality in a compression and a pair of optimizers with different Clifford orbits.
const assert=require('node:assert/strict');
const {sum,xor,range,geometry,direct,poly,compress}=require('./206-check.cjs');
const rank=rows=>{
 const basis=new Map();
 for(let x of rows){
  while(x){const k=31-Math.clz32(x);if(!basis.has(k)){basis.set(k,x);break;}x^=basis.get(k);}
 }
 return basis.size;
};
const gcd=(a,b)=>b?gcd(b,a%b):a;
function constraints(S){
 // Affine evaluations on S have dimension rank([1 S]).
 // All 4-point tests give a basis of the dual iff the dimensions add to |S|.
 const checks=[];
 for(let i=0;i<S.length;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){
  const l=S.indexOf(S[i]^S[j]^S[k]);
  if(l>=0&&l<k)checks.push((1<<i)^(1<<j)^(1<<k)^(1<<l));
 }
 const affine=rank(S.map(x=>x|64)),test=rank(checks);
 assert(affine+test<=S.length);
 return {size:S.length,affine,test,extra:S.length-affine-test};
}
const counts={prefixes:0,smallSubsets:0,oneMorePoint:0,denseSets:0,fibres:0,orders:0};
for(let n=0;n<=24;n++){
 assert.equal(constraints(range(n)).extra,0);counts.prefixes++;
}
for(let mask=0;mask<256;mask++){
 const A=range(8).filter(k=>(mask>>k)&1);
 assert.equal(constraints(A).extra,0);counts.smallSubsets++;
 assert.equal(constraints([...A,8]).extra,0);counts.oneMorePoint++;
}
for(let k=0;k<=16;k++){
 assert.equal(constraints(range(16).filter(i=>i!==k)).extra,0);counts.denseSets++;
}
// In the initial segments, test both occupied projections and split fibres.
for(let r=1;r<=32;r++)for(let h=1;h<32;h++){
 const P=range(32).filter(x=>x<(x^h)&&x<r);
 const B=P.filter(x=>(x^h)>=r);
 assert.equal(constraints(P).extra,0);assert.equal(constraints(B).extra,0);
 counts.fibres++;
}
// Check all adjacent tie patterns through rank 17. A pair is unequal if
// at least one strict adjacent descent lies in the associated interval.
const cached=new Map();
for(let r=1;r<=17;r++){
 const n=2**Math.ceil(Math.log2(r));
 for(let h=1;h<n;h++){
   const tests=range(n).filter(i=>i<(i^h)&&i<r).map(i=>[i,(1<<Math.min(r,i^h))-(1<<i)]);
   for(let mask=1<<(r-1);mask<(1<<r);mask++){
     let key=0;for(const [x,b] of tests)if(mask&b)key|=1<<x;
     if(!cached.has(key)){
       const set=range(32).filter(x=>key&(1<<x));
       const d=constraints(set);assert.equal(d.extra,0);cached.set(key,d);
     }
     counts.orders++;
   }
 }
}
counts.distinctUnequalSets=cached.size;
const a=[200,10,10,10,9,8,8,8,7,6,6,6,5,5,5,4,3,2,...Array(14).fill(0)].map(BigInt);
const b=a.slice();[b[16],b[18]]=[b[18],b[16]];
const tailsq=sum(a.slice(1).map(x=>x*x));
assert(25n*tailsq<=a[0]**2n&&180n*tailsq**2n<=a[0]**4n);
assert.deepEqual(compress(b,2),a);
const unequal=range(32).filter(x=>x<(x^2)&&a[x]!==a[x^2]);
assert.deepEqual(unequal,[0,4,8,13,16,17]);assert.equal(xor(unequal),0);
const test=constraints(unequal);
assert.deepEqual(test,{size:6,affine:5,test:0,extra:1});
const G=geometry(32),p=direct(a),den=(a[0]**2n+tailsq)**4n,d=gcd(p,den);
assert.equal(poly(a,G).total,p);assert.equal(poly(b,G).total,p);assert.equal(direct(b),p);
let spectra=0;
const split=[0,0];
for(let mask=0;mask<64;mask++){
 const q=a.slice();
 for(let i=0;i<6;i++)if(mask&(1<<i)){
   const x=unequal[i];[q[x],q[x^2]]=[q[x^2],q[x]];
 }
 assert.equal(direct(q),p);
 const singles=[200n,9n,7n,4n,3n,2n].map(x=>q.indexOf(x));
 assert([0,2].includes(xor(singles)));
 split[xor(singles)/2]++;spectra++;
}
const labels=q=>[200n,9n,7n,4n,3n,2n].map(x=>q.indexOf(x));
assert.equal(xor(labels(a)),2);assert.equal(xor(labels(b)),0);
console.log(JSON.stringify({counts,tailNormSquared:String(tailsq),unequal,test,spectra,split,
 anchors:[labels(a),labels(b)],xorOfAnchors:[xor(labels(a)),xor(labels(b))],
 purity:String(p/d)+'/'+String(den/d),rawNumerator:String(p),rawDenominator:String(den)},null,2));
