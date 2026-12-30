"use strict";
// Exact rational checks for 155A. No external dependencies.
// Run with node 155A-verify.cjs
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
function test(m,n,goal){
 const N=m===1?2:m===2?n+2:2*n+2;
 const others=m===1?[[-1,1,1]]:m===2?[[-1,n+1,n+1]]:[[-1,1,1],[0,1,2*n]];
 const v=upper(n,N,others,80);
 assert(sub(v,r(-goal,1000))[0]<0n,"bound at m="+m+" n="+n);
 console.log("m="+m,"n="+n,"strict upper (1e-6)",String(v[0]*1000000n/v[1]+1n));
}
const rows=[[1,[306,452,201]],[2,[397,800,1062,1036,543]],[3,[435,927,1339,1541,1383,673]]];
for(const [m,targets] of rows)targets.forEach((t,i)=>test(m,i+2,t));
console.log("155A PASS 14 spectral upper bounds with infinite tails");
