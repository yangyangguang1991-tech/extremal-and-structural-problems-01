'use strict';
const assert=require('node:assert/strict');
const {cb,frame,pauli,state,exterior,report}=require('./186-frames.cjs');
const sum=a=>a.reduce((x,y)=>x+y,0);
const count=m=>m?1+count(m&(m-1)):0;
const F=Array.from({length:256},(_,i)=>i).filter(m=>count(m)===4);
const pattern=m=>(m&1?2:0)+(m&2?4:0)+(m&128?0:1);
const hist=Array(8).fill(0);
for(const m of F){
 let v=0;
 for(let i=0;i<8;i++)if(m>>i&1)v^=i;
 if(v===0)hist[pattern(m)]++;
}
assert.deepEqual(hist,[2,1,2,2,2,2,1,2]);
// Multiplicities after summing the T and H rows over five ordinary indices.
const W=[2,3,4,5,6],mask=k=>1<<k,reg=W.reduce((n,i)=>n|mask(i),0);
let rowTests=0;
for(const m of F){
 const j=pattern(m),inside=h=>+((h&m)===m),has=h=>+((h&m)===h);
 const n=(z,k=1)=>+(j===z)*k;
 assert.equal(sum(W.map(i=>has(3|mask(i)))),n(7,2)+n(6));rowTests++;
 for(const [X,hi] of [[1,2],[2,4]]){
  assert.equal(sum(W.map(i=>has(X)*inside((reg|3)^mask(i)))),3*n(7)+2*n(1|hi));rowTests++;
  assert.equal(sum(W.map(i=>has(X)*inside((reg|X|128)^mask(i)))),3*n(hi)+2*n(1|hi));rowTests++;
 }
}
let integrals=0,branches=0;
for(let a=0;a<=16;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++){
 const M=2+a+b+c;
 const knots=[0,2+c,2+b,2+a,M];
 for(let j=0;j<6;j++){
   const I=i=>Number(i===j);
   const xs=[-I(0)-a*I(1)-b*I(2)-c*I(3),
      c*I(4)-(a-c)*I(1)-(b-c)*I(2)-c*I(5),
      b*I(4)-(a-b)*I(1)-c*I(5), b*I(4)-c*I(5),0];
   const area=sum(xs.slice(1).map((v,k)=>(v+xs[k])*(knots[k+1]-knots[k])));
   const rhs=[-2-c,2*c-4*a-a*a,2*c-4*b-b*b,2*c-4*c-c*c,2*c+b*c+2*a*b,-c*(2+2*a+b)][j];
   assert(area===rhs);integrals++;
 }
}
for(let a=1;a<=12;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++){
 const S=a*a+b*b+c*c,h=a+b+c,R=a*b+a*c+b*c,P=a*b*c;
 assert(S>=R&&h*R>=9*P&&R**2>=4*a*P);
 const D=7*a;
 assert(6*D**2-8*h*D-56*R+17*S>=0);
 assert(6*D**2+8*(-3.5*a+1.5*(b+c))*D-16*a*(b+c)-40*R>=0);
 for(let t=4;t<=12;t++){
  const d=a;
  // r=(ta,tb,tc)/d. The inequality is multiplied by 8*d^4.
  const w=4*d**4-28*h*t*d**3-56*R*t**2*d**2+7*S*t**2*d**2+14*h*R*t**3*d-98*P*t**3*d+21*R**2*t**4;
  assert(w>=0);branches++;
 }
}
// Independent integer comparison for the coefficients collected in W.
// Use both signs of IEEE zero as integer zero in the area audit above.
let coefficients=0;
for(let a=1;a<=20;a++)for(let b=1;b<=a;b++)for(let c=1;c<=b;c++){
  const r=[a,b,c],h=a+b+c,R=a*b+a*c+b*c,Q=a*b*c,S=a*a+b*b+c*c;
  const xv=4*S+8*R*h+12*R*R-8*(4*Q+2*R)+48*Q*h;
  const yv=9*sum(r.map(v=>(Q/v)**2*(1+2*v)))
    +3*sum(r.map((v,i)=>v*v*(1+2*r[(i+1)%3])*(1+2*r[(i+2)%3])))
    -6*(1+2*a)*(1+2*b)*(1+2*c);
  const combined=-6-12*h-40*R-80*Q+7*S+14*h*R-18*Q+21*R*R;
  assert.equal(xv+yv,combined+42*Q*h+18*Q*R);coefficients++;
}
const patterns=[
 [18,12,10,10,10,10,10,1],[42,14,12,12,12,12,12,9],[25,23,10,10,10,10,10,8],
 [50,49,10,10,10,10,10,9],[48,45,5,5,5,5,5,4],[12,12,11,11,11,11,11,3],
 [72,64,8,8,8,8,8,1],[83,81,9,9,9,9,9,1],[86,82,10,10,10,10,10,1],
 [9,8,8,8,8,8,8,1],[20,17,8,8,8,8,8,8],[12,12,12,12,12,12,12,8]
];
const evidence=[];
function gcd(x,y){return y?gcd(y,x%y):x;}
for(const a of patterns){
 assert(a.slice(2,7).every(x=>x===a[2])&&a[0]>=a[1]&&a[1]>=a[2]&&a[2]>=a[7]&&a[7]>0);
 assert(4*a[1]<=5*a[2]||4*a[2]<=5*a[7]||(a[1]>=8*a[2]&&a[2]>=8*a[7]));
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
console.log(JSON.stringify({hist,rowTests,integrals,branches,coefficients,...report,evidence},null,2));
