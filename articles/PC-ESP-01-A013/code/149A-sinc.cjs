'use strict';
// Exact outward bounds. Floating point is used only to choose trial integers;
// the required bound is verified by integer powers.
const Q=10n**15n, PI=3141592653589793n, PU=PI+1n;
const R=192n, K=48n;
function up(n,d){return (n+d-1n)/d}
function ok(condition,message){if(!condition)throw new Error(message)}
function rootHigh(x,n,d){
 const v=BigInt(Math.ceil(Number(Q)*(Number(x)/Number(Q))**(Number(n)/Number(d))))+4n;
 ok(v**d>=x**n*Q**(d-n),'root');
 return v;
}
function recipPower(x){
 const v=BigInt(Math.ceil(Number(Q)*(Number(x)/Number(Q))**(-10/11)))+4n;
 ok(v**11n*x**10n>=Q**21n,'reciprocal');
 return v;
}
// sin(t)^2, t=(j+1/2)pi/R; by reflection t<=pi/2.
function sinSquare(j){
 if(2n*j>=R)j=R-1n-j;
 const t=up((2n*j+1n)*PU,2n*R);
 let lo=t,hi=t,A=t;
 for(let k=1n;k<=10n;k++){
   const den=Q*Q*(2n*k)*(2n*k+1n);
   lo=lo*t*t/den;hi=up(hi*t*t,den);
   A+=(k%2n?-lo:hi);
 }
 return up(A*A,Q);
}
function sinhT(t,upper){
 let u=t,x=t;
 for(let k=1n;k<=12n;k++){
  const den=Q*Q*(2n*k)*(2n*k+1n);
  u=upper?up(u*t*t,den):u*t*t/den;
  x+=u;
 }
 return upper?x+1n:x;
}
let vals=[];
for(let j=0n;j<R;j++)vals.push(sinSquare(j));
const delta2=up(PU*PU,R*R*Q);
const T1=(2n*K-1n)*PI/2n,T2=(2n*K+1n)*PI/2n;
for(let i=0n;i<=18n;i++){
 let a=Q*i/40n,b=sinhT(a,true),sh2=up(b*b,Q);
 let sum=0n;
 for(let k=0n;k<K;k++) {
   let err=k===0n?up(delta2,4n):up(delta2*Q*Q,4n*k*k*PI*PI);
   for(let j=0n;j<R;j++){
      const t=(2n*(k*R+j)+1n)*PI/(2n*R);
      const sample=up((vals[j]+sh2)*Q*Q,t*t+a*a);
      sum+=rootHigh(sample+err,21n,22n);
   }
 }
 const tail=up(rootHigh(Q/2n+sh2,21n,22n)*(recipPower(T1)+recipPower(T2))*11n,20n*Q);
 const M=up(2n*sum,R)+up(2n*tail*Q,PI);
 const target=i===0n?21n*Q/20n:sinhT(21n*a/10n,false)*Q/(2n*a);
 // M < (1-1/4000) target^(10/11)
 ok((M*4000n)**11n<3999n**11n*target**10n*Q,'small height node '+i);
}
console.log('All 19 small-height nodes and all power comparisons passed.');
