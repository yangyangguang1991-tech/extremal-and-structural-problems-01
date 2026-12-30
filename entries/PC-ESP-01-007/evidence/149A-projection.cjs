'use strict';
// Rational certificates for 149A. All real numbers below are integers / Q.
// Array indices use exact small integers.
const Q=10n**28n, U=6000n;
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
const up=(n,d)=>(n+d-1n)/d;
const upperMul=(x,y)=>up(x*y,Q);
const lowerMul=(x,y)=>x*y/Q;
// For u>=0 use (1-u/2^32)^(2^32) <= exp(-u) <= (1+u/2^32)^(-2^32).
const B=2n**32n;
function expLower(t){
 if(t>=B*Q)return 0n;
 let r=Q-up(t,B);
 for(let k=0;k<32;k++)r=lowerMul(r,r);
 return r;
}
function expUpper(t){
 let r=up(B*Q*Q,B*Q+t);
 for(let k=0;k<32;k++)r=upperMul(r,r);
 return r;
}
function small(n,d,X,S,slack){
 n=BigInt(n);d=BigInt(d);
 const x=BigInt(X)*Q/100n,s=BigInt(S)*Q/1000n;
 const A=upperMul(Q+s,Q+s)-lowerMul(expLower(up(x*n,d)),lowerMul(Q-s,Q-s));
 let g=Q;
 for(let k=0n;k<4096n;k++){
   // gamma(1/2+delta)/(sqrt(pi)*gamma(1+delta)), delta=n/(d-n)
   const num=((k+1n)*(d-n)+n)*(2n*k+1n);
   const den=(k+1n)*((2n*k+1n)*(d-n)+2n*n);
   g=up(g*num,den);
 }
 const R=up(g*Q,4n*s),T=Q-expUpper(x);
 // A^d R^(d-n) < T^n slack^d, all bases use the same scale
 const K=slack?Q*1002n/1000n:Q;
 assert(A**d*R**(d-n)*Q**(2n*n) < T**n*K**d*Q**d,'small-x endpoint');
}
function large(l,r,X) {
 const x=BigInt(X)*Q/100n, z=expUpper(x);
 const coth=i=>{const f=expUpper(i*Q/30n);return up((Q+f)*Q,Q-f)};
 let cells=[];
 for(let i=1n;i<=720n;i++){
   const t=up((2n*i+1n)*Q,60n), Z=up(x*(coth(i)+coth(i+1n)),4n*Q);
   cells.push([t,Z,expLower(t)]);
 }
 let L=BigInt(l),R=BigInt(r);
 assert(L>0n&&R<=U/3n,'large interval');
 let count=0;
 for(let a=L;a<R;a+=3n){
   let b=R<a+3n?R:a+3n;
   const power=up(Q*987n*a*a,100n*U*U);
   const sinc=Q-up(power,6n)+power*power/(120n*Q)-up(power**3n,5040n*Q*Q);
   let V0=0n,V1=0n;
   for(let [t,Z,e] of cells){
     let m=t>Z?a:b;
     const k=expLower(up((U-m)*t+m*Z,U));
     V0+=k;V1+=lowerMul(k,e);
   }
   const I0=lowerMul(sinc*a/U,V0/30n),I1=lowerMul(sinc*a/U,V1/30n);
   const rhs=up(b*z*(2n*U*(Q-z)+(U-a)*z),2n*U*U*(Q-z));
   assert(lowerMul(I0,I0)+lowerMul(I1,I1)>rhs,'large-x endpoint '+a);
   count++;
 }
 return count;
}
const grid=[
 [[1,6],[1,4],330,420],
 [[1,4],[3,10],310,375],
 [[3,10],[8,25],294,355],
 [[8,25],[1,3],290,340]
];
let total=0;
for(let [l,r,x,s] of grid){
 for(let [n,d] of [l,r]) {
    small(n,d,x,s,x===290);
    if(x===290)small(n,d,270,s,false);
 }
 total+=large(BigInt(l[0])*U/BigInt(l[1]),BigInt(r[0])*U/BigInt(r[1]),x);
}
console.log('10 small-x endpoints, '+total+' large-x subintervals passed.');
function other(){
 // alpha in [1/3, 0.953], X=3. Normalize integral via beta*exp(-beta*u).
 const x=3n*Q,z=expUpper(x);
 const coth=i=>{const f=expUpper(i*Q/30n);return up((Q+f)*Q,Q-f)};
 const tabs=[];
 for(let i=1n;i<=480n;i++)tabs.push([up((2n*i+1n)*Q,60n),up(x*(coth(i)+coth(i+1n)),4n*Q)]);
 const t0=up(481n*Q,30n), Z0=up(x*coth(481n),2n*Q);
 let count=0;
 for(let a=2000n;a<5718n;a+=3n){
  let b=a+3n, beta=U-a, v=a<=beta?a:beta;
  const power=up(Q*987n*v*v,100n*U*U);
  let sinc=Q,lo=Q,hi=Q;
  for(let j=1n;j<=7n;j++){
    let den=Q*2n*j*(2n*j+1n);
    lo=lo*power/den;hi=up(hi*power,den);
    sinc+=(j%2n?-hi:lo);
  }
  let V=0n;
  for(let [t,Z] of tabs)V+=expLower(up(beta*t+b*Z,U));
  const mass=V*beta/(30n*U)+expLower(up(beta*t0+b*Z0,U));
  const M=lowerMul(sinc*v/beta,mass);
  const rhs=up(b*z*(2n*U*(Q-z)+(U-a)*z),2n*U*U*(Q-z));
  assert(lowerMul(M,M)>rhs,'other large-x '+a);
  count++;
 }
 return count;
}
console.log('Further '+other()+' large-x subintervals passed.');
