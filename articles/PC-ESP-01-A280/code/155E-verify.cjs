"use strict";
// Exact concentration levels and a conservative two-cap bound. No dependencies.
// Run with node 155E-verify.cjs
function gcd(a,b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a,b] = [b,a%b];
  return a;
}
function ratio(a,b=1n) {
  if (b===0n) throw Error("Zero denominator");
  if (b<0n) {a=-a;b=-b;}
  const g=gcd(a,b);
  return [a/g,b/g];
}
function binary([a,b],op,[c,d]) {
  switch(op) {
    case "+": return ratio(a*d+b*c,b*d);
    case "-": return ratio(a*d-b*c,b*d);
    case "*": return ratio(a*c,b*d);
    case "/": return ratio(a*d,b*c);
    case "^":
      if(d!==1n || c<0n) throw Error("Bad exponent");
      return ratio(a**c,b**c);
    default: throw Error("Unexpected operation");
  }
}
const r=(k,l=1)=>ratio(BigInt(k),BigInt(l));
const add=(a,b)=>binary(a,"+",b),mul=(a,b)=>binary(a,"*",b);
const sub=(a,b)=>binary(a,"-",b),div=(a,b)=>binary(a,"/",b);
function assert(b,msg){if(!b)throw Error(msg);}
function sqrtFloor(x) {
  let lo=0n,hi=1n;while(hi*hi<=x)hi*=2n;
  while(hi-lo>1n){let m=(lo+hi)/2n;if(m*m>x)hi=m;else lo=m;}
  assert(lo*lo<=x&&(lo+1n)**2n>x,"root");return lo;
}
// Rational enclosures of log(a/b) after reducing to [1,2].
function logs(a,b=1){
  assert(a>=b&&b>0,"log domain");
  if(a>2*b){
    const t=logs(a,b*2),u=logs(2);
    return [add(t[0],u[0]),add(t[1],u[1])];
  }
  const x=r(a-b,a+b),xx=mul(x,x);let v=mul(r(2),x),l=r(0);
  for(let i=0;i<18;i++){l=add(l,div(v,r(2*i+1)));v=mul(v,xx);}
  return [l,add(l,div(v,mul(r(37),sub(r(1),xx))))];
}
function harmonic(n) {let x=r(0);for(let j=1;j<=n;j++)x=add(x,r(1,j));return x;}
function addition(n,k,t) {
  if(!k)return r(1);
  let a=r(1),b=t;
  for(let j=1;j<k;j++){
    let c=div(sub(mul(r(2*j+n-1),mul(t,b)),mul(r(j),a)),r(j+n-1));
    a=b;b=c;
  }
  return b;
}
const scale=10n**16n;
function factor(n,k) {
  let v=1n;for(let i=0;i<n;i++)v*=BigInt(k+i);
  const q=BigInt(k*(k+n-1))**BigInt(n);
  const root=sqrtFloor((v*scale)**2n/q);
  assert(root>=scale,"spectral positivity");return ratio(root+1n-scale,scale);
}
function upper(n,N,others,terms){
  const lg=logs(2),h=harmonic(n-1);
  const mean=n%2?sub(sub(h,harmonic((n-1)/2)),lg[0]):sub(add(lg[1],harmonic(n/2-1)),h);
  let val=logs(N)[1];
  for(const [a,b,c] of others) {
    val=add(val,mul(r(n*c,2),sub(mean,logs(b-a,b)[0])));
  }
  for(let k=1;k<=terms;k++){
    let weight=r(1);
    for(const [a,b,c] of others)weight=add(weight,mul(r(c),addition(n,k,r(a,b))));
    assert(weight[0]>=0n&&sub(r(N),weight)[0]>=0n,"zonal matrix");
    val=add(val,mul(r(n*(2*k+n-1),2*k*(k+n-1)),mul(factor(n,k),weight)));
  }
  const a=n*(n-1)*(n-2);
  assert(a<=12*terms*terms,"tail ratio");
  return add(val,r(n*N*a,12*terms*terms));
}
// delta <= d1/d2, cap cosine <= a1/a2.
for (const [n,d1,d2,a1,a2,threshold] of [[3,4,125,51,100,452],[4,53,5000,3,10,201]]) {
  const delta=r(d1,d2),a=r(a1,a2);
  const less=(x,y)=>sub(x,y)[0]<0n;
  assert(less(mul(r(8),delta),mul(a,a)),"transverse direction");
  assert(less(mul(r(16),delta),r(3,5)),"angle between centers");
  assert(less(r(3*25,5*49),r(1,2)),"cross comparison");
  const slope=div(logs(2*a2,a2-a1)[1],add(r(1),a));
  const lip=mul(mul(mul(r(n,2),add(r(7),a)),slope),delta);
  const mix=mul(mul(r(n-1,2),delta),logs(d1+d2,d1)[1]);
  const total=add(lip,mix);
  // Recompute the concentration constant including the infinite tail.
  const B=upper(n,2,[[-1,1,1]],80);
  assert(less(B,r(-threshold,1000)),"concentration");
  assert(less(total,r(n===3?447:198,1000)),"explicit error");
  assert(less(add(B,total),r(n===3?-5:-3,1000)),"strict negativity");
  console.log("155E n="+n,"error < "+(total[0]*1000000n/total[1]+1n)+"e-6",
    "F < "+(add(B,total)[0]*1000000n/add(B,total)[1]+1n)+"e-6");
}
console.log("155E PASS: both dimensions, with exact upper enclosures.");
