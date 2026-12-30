'use strict';
// Finite algebra audit. All inputs below are small integers. This is not a numerical optimizer.
const assert=require('node:assert/strict');
const I=[0,1,2],pairs=[[0,1],[0,2],[1,2]];
const det=A=>A.length===0?1:A[0].reduce((s,v,j)=>s+(j%2?-1:1)*v*det(A.slice(1).map(b=>b.filter((_,k)=>j!==k))),0);
const rows=[[-1,0,0,0],[0,-1,0,0],[0,0,-1,0],[1,1,0,2],[1,0,1,2],[0,1,1,2]];
const corners=new Set();
let triples=0;
for(let i=0;i<4;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<6;k++){
 const t=[rows[i],rows[j],rows[k]],A=t.map(u=>u.slice(0,3)),d=det(A);triples++;
 if(!d)continue;
 const s=I.map(m=>det(A.map((u,r)=>u.map((v,l)=>l===m?t[r][3]:v))));
 assert(s.every(v=>v%d===0));
 const v=s.map(a=>a/d);
 if(rows.every(([x,y,z,r])=>v[0]*x+v[1]*y+v[2]*z<=r))corners.add(v.join(''));
}
assert.deepEqual([...corners].sort(),['000','002','020','111','200']);
const pts=[...corners].map(s=>s.split('').map(Number));
const sum=v=>v.reduce((a,b)=>a+b,0);
const vals={intersectionTests:triples,doubledVertices:[...corners].sort(),orderedTriples:0,vertexTests:0,smallThresholds:0,largeWitnessTests:0,boundaryTests:0};
const max=27;
for(let a=0;a<=max;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++){
 const r=[a,b,c],R=sum(r);vals.orderedTriples++;
 const l=a*a-(a-b)**2-(a-c)**2, m=b*b-(b-c)**2;
 assert.equal(l,2*b*c-(a-b-c)**2);assert.equal(m+c*c,2*b*c);
 const rhs=Math.max(6*b*b,3*(2*a*(b+c)-a*a));
 for(const [x,y,z] of pts){
   // x,y,z lie in twice the pair-sum polytope, so bounds below are doubled.
   const gain=3*(l*x+m*y+c*c*z);
   assert(gain<=12*b*c&&gain<=rhs);vals.vertexTests++;
 }
 for(const unit of [1,2,5,9,13,27]){
   if(c<=unit)for(const d of r){
     const t=2*unit+d,h=[unit,unit,unit+d-c],h0=unit-c;
     assert.equal(sum(h)-h0,t);assert(h0>=0&&h.every(q=>q>=h0));
     const y=[0,0,0];let high,low;
     for(let mask=0;mask<8;mask++){
       const on=I.filter(i=>mask>>i&1);
       const weight=unit+sum(I.map(i=>I.every(j=>j===i||on.includes(j))?r[i]:0));
       const affine=h0+sum(on.map(i=>h[i]-h0)),rem=Math.max(0,weight-affine);
       if(on.length===0)low=rem;
       if(on.length===1)assert.equal(rem,0);
       if(on.length===2)y[I.find(i=>!on.includes(i))]=rem;
       if(on.length===3)high=rem;
     }
     assert.equal(low,c);assert.deepEqual(y,r.map(w=>Math.max(0,w-d)));
     assert(high>=sum(y));assert.equal(low+high+2*sum(y),R-d+2*sum(y));vals.smallThresholds++;
   }
   if(b>unit)continue;
   const u=b+c;
   // Complete the square at t=(b+c)/2, with common denominator cleared.
   assert.equal(36*(4*unit*unit+4*a*unit+4*unit*u+9*a*a+u*u-14*a*u),
     4*(9*a-7*u+2*unit)**2+32*(2*unit-u)*(2*unit+5*u));
   for(const s of [[12,12,12],...I.flatMap(i=>[2,3,4,6].map(k=>I.map(j=>j===i?12/k:12*k)))])
   for(const [d,p] of [[0,[0,0,0]],...pts.map(v=>[2,v])]){
     // Multiply the normalized scalar cost by 24 times unit squared.
     let cost=24*unit*unit+2*unit*sum(I.map(i=>s[i]*r[i]*(2-p[i])));
     cost+=12*sum(I.map(i=>r[i]**2*(d-p[i])));
     for(const [i,j] of pairs)cost+=24*r[i]*r[j]*(2-p[i]-p[j]);
     assert(cost>=14*Math.min(12*b*c,rhs));vals.largeWitnessTests++;
     if(b===unit)vals.boundaryTests++;
   }
 }
}
console.log(JSON.stringify(vals,null,2));
