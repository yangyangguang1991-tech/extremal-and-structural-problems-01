'use strict';
const assert=require('node:assert/strict'),{cb,frame,state,pauli,exterior,report}=require('./186-frames.cjs');
const V=[0,1,2,3],edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const sum=a=>a.reduce((x,y)=>x+y,0),prod=a=>a.reduce((x,y)=>x*y,1);
const triples=V.map(i=>V.filter(j=>j!==i));
let choices=0,stars=0,triangles=0,small=0,large=0,atOne=0,parameterCount=0;
for(let a=0;a<=13;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++)for(let d=0;d<=c;d++){
  const u=[a,b,c,d],w=edges.map(([i,j])=>u[i]*u[j]),s=[0,1,2].map(i=>w[i]+w[5-i]),K2=prod(s);
  let total=0;
  const marginal=edges.map(()=>0);
  for(let mask=0;mask<8;mask++){
    const chosen=[0,1,2].map(i=>mask>>i&1?5-i:i),deg=V.map(i=>sum(chosen.map(j=>+edges[j].includes(i))));
    const z=prod(chosen.map(j=>w[j]));total+=z;choices++;
    for(const j of chosen)marginal[j]+=z;
    if(deg.includes(3)){
       assert.deepEqual(deg.sort(),[1,1,1,3]);stars++;
    }else{
       const miss=deg.indexOf(0);assert(miss>=0);assert.deepEqual(deg.sort(),[0,2,2,2]);triangles++;
       const v=prod(triples[miss].map(i=>u[i]));assert.equal(z,v*v);
       if(z){
         for(let i=0;i<3;i++)for(let j=0;j<i;j++)
           assert(w[chosen[i]]*w[chosen[j]]*K2>=s[i]*s[j]*z);
       }
    }
  }
  assert.equal(total,K2);
  for(let j=0;j<6;j++)assert.equal(marginal[j]*s[Math.min(j,5-j)],w[j]*K2);
  // Use dimensionless increments u_i/h. Test both sides of the threshold and its boundary.
  for(const h of [1,2,3,5,8,13]){
    parameterCount++;const v=Math.min(...s);
    if(v<=h*h){small++;if(v===h*h)atOne++;}else large++;
  }
}
const patterns=[
 [19,16,12,8,2,2,2,2],[16,14,11,9,9,9,9,9],[12,8,5,4,2,2,2,2],
 [17,10,5,3,3,3,3,3],[7,6,5,4,3,3,3,3],[3,3,3,3,2,2,2,2],
 [20,20,20,20,9,7,3,1],[11,11,11,11,10,9,8,7],[12,12,12,12,6,4,3,2],
 [21,21,21,21,21,7,5,3],[24,24,24,24,24,8,6,1],[6,6,6,6,5,4,3,1]
];
const evidence=[];
function gcd(x,y){return y?gcd(y,x%y):x;}
for(const a of patterns){
 const h=a[3]===a[0]?a[0]:a[7];
 assert(a.filter(x=>x===h).length>=4&&(a[0]===h||a[7]===h));
 const ideal=cb(a),den=BigInt(sum(a.map(x=>x*x)))**4n,g=gcd(ideal.bound,den);
 for(const [n,l] of [[8,0],[16,0],[8,2],[16,2]]){
   const q=frame(n,l),s=state(q,q,a),v=pauli(s),f=s.scale**8n;
   const {lin,quad}=exterior(s,state(q,q,a.map(x=>x*x)));
   assert(lin<=ideal.lin*f&&quad<=ideal.quad*f);
   const bound=ideal.invariant*f+96n*quad+72n*lin;
   assert(v<=bound&&bound<=f*ideal.bound);
   if(!l){assert.equal(v,f*ideal.bound);report.exactCB++;}
   if(v<f*ideal.bound)report.strict++;
   report.paired++;
 }
 for(const [n,m] of [[8,16],[16,32]]){
   const q=state(frame(n,2),frame(m,2),a),v=pauli(q);
   assert(v<=ideal.bound*q.scale**8n);
   if(v<ideal.bound*q.scale**8n)report.strict++;
   report.rectangular++;
 }
 evidence.push({amplitudes:a,purity:(ideal.bound/g)+'/'+(den/g)});
 report.spectra++;
}
console.log(JSON.stringify({choices,stars,triangles,parameterCount,small,large,atOne,...report,evidence},null,2));
