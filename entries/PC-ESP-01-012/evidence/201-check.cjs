'use strict';
const assert=require('node:assert/strict');
const {cb,frame,pauli,state,exterior,report}=require('./186-frames.cjs');
const sum=a=>a.reduce((x,y)=>x+y,0);
// The 14 xor-zero four-sets in a sorted frame, classified by (in 0, out 6, out 7).
const hist=Array(8).fill(0);
for(let m=0;m<256;m++){
 const T=Array.from({length:8},(_,i)=>i).filter(i=>m>>i&1);
 if(T.length===4&&T.reduce((p,q)=>p^q,0)===0)hist[(m&1)+2*(1-(m>>6&1))+4*(1-(m>>7&1))]++;
}
assert.deepEqual(hist,[2,1,2,2,2,2,1,2]);
function bin(n,k){return k<0||k>n?0:k===0?1:bin(n-1,k-1)+bin(n-1,k);}
const poly=[5,14,-38,0,0,0,38],pieces=[];
for(const [l,r] of [[0,2],[2,3],[3,4]]){
 const a=poly.map((_,j)=>sum(poly.map((v,k)=>k<j?0:v*4**(6-k)*bin(k,j)*l**(k-j)*(r-l)**j)));
 const b=poly.map((_,i)=>sum(a.slice(0,i+1).map((v,j)=>v*bin(i,j)*(60/bin(6,j)))));
 assert(b.every(n=>Number.isSafeInteger(n)&&n>0&&n%4===0));
 pieces.push(b.map(v=>v/4));
}
let knots=0,triangles=0,vertices=0,small=0;
const extreme=[[0,0,0,0],[2,0,0,0],[2,2,0,0],[2,0,2,0],[2,0,0,2],[2,1,1,1]];
for(let a=0;a<=20;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++){
 for(const t0 of [c,b,a]){
  const D=20,t=2*D+t0,O=D-c,h=[D,D,D+t0-c],s=[a,b,c];
  const R=s.map(x=>Math.max(0,x-t0)),M=2*D+sum(s);
  assert.equal(sum(h)-O,t);
  assert(M-t-c-sum(R)>=c);
  for(let m=0;m<8;m++){
   const included=i=>m>>i&1;
   const inc=(z,i)=>z+included(i)*(h[i]-O);
   const affine=[0,1,2].reduce(inc,O);
   const actual=D+sum(s.map((x,i)=>(m|(1<<i))===7?x:0));
   const pos=m===0?c:m===7?M-t-c:sum(R.map((x,i)=>m===(7^(1<<i))?x:0));
   assert.equal(Math.max(0,actual-affine),pos);knots++;
  }
 }
}
for(let a=0;a<=32;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++){
 assert(2*a*b+a*c<=a*a+b*b+c*c+b*c);small++;
}
for(const D of [4,7,10,13,16])for(let a=1;a<=D*D;a++)
 for(let b=1;b<=a&&a*b<=D*D;b++)for(let c=1;c<=b;c++){
   const r=[a,b,c],k=D**4-(a*b)**2;
   const L=2*b*c-(a-b-c)**2,N=2*b*c-c*c,H=c*c;
   const F=3*Math.max(0,2*L,2*N,2*H,L+N+H);
   assert(F<=12*b*c&&F<=3*Math.max(2*b*b,2*a*(b+c)-a*a));
   for(const [d,...p] of extreme){
    let rhs=2*D**6;
    for(let i=0;i<3;i++){
      rhs+=2*r[i]*(2-p[i])*D**5+k*r[i]**2*(d-p[i]);
      for(let j=0;j<i;j++)rhs+=2*k*r[i]*r[j]*(2-p[i]-p[j]);
    }
    assert(Number.isSafeInteger(rhs)&&2*k*F<=rhs);vertices++;
   }
   triangles++;
 }
const patterns=[
 [20,8,8,8,8,8,5,2],[9,8,8,8,8,8,7,3],[18,9,9,9,9,9,3,1],
 [12,6,6,6,6,6,3,2],[12,8,8,8,8,8,4,1],[24,6,6,6,6,6,2,1],
 [36,12,12,12,12,12,4,1],[31,10,10,10,10,10,3,2],[40,10,10,10,10,10,4,1],
 [6,6,6,6,6,6,4,1],[20,8,8,8,8,8,8,5],[14,7,7,7,7,7,7,7]
];
const evidence=[];
function gcd(x,y){return y?gcd(y,x%y):x;}
for(const a of patterns){
 assert(a.slice(1,6).every(x=>x===a[1])&&a[0]>=a[1]&&a[1]>=a[6]&&a[6]>=a[7]&&a[7]>0);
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
console.log(JSON.stringify({hist,pieces,knots,small,triangles,vertices,...report,evidence},null,2));
