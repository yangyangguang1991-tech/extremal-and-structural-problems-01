"use strict";
// Exact rational checks for 155. Rational primitives adapted from 149J. No external dependencies.
// Run with node ./155-verify.cjs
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
  assert(root>=scale,"spectral positivity");return ratio(root-scale,scale);
}
function lower(n,N,others,terms){
  const lg=logs(2),h=harmonic(n-1);
  const mean=n%2?sub(sub(h,harmonic((n-1)/2)),lg[1]):sub(add(lg[0],harmonic(n/2-1)),h);
  let val=logs(N)[0];
  for(const [a,b,c] of others) {
    val=add(val,mul(r(n*c,2),sub(mean,logs(b-a,b)[1])));
  }
  for(let k=1;k<=terms;k++){
    let weight=r(1);
    for(const [a,b,c] of others)weight=add(weight,mul(r(c),addition(n,k,r(a,b))));
    assert(weight[0]>=0n,"zonal matrix");
    val=add(val,mul(r(n*(2*k+n-1),2*k*(k+n-1)),mul(factor(n,k),weight)));
  }
  return val;
}
function test(m,n,goal){
 let N=m===1?2:m===2?n+2:2*n+2;
 let others=m===1?[[-1,1,1]]:m===2?[[-1,n+1,n+1]]:[[-1,1,1],[0,1,2*n]];
 let v=lower(n,N,others,30);
 assert(sub(v,r(goal,1000))[0]>0n,"bound at m="+m+" n="+n);
 console.log("m="+m,"n="+n,"certified floor of 1e6 times lower bound",String(v[0]*1000000n/v[1]));
}
const rows=[[1,5,[725,2785,6686,13648]],
 [2,7,[442,2491,5974,11618,20574]],
 [3,8,[141,2240,5679,11065,19320,31870,50961,80191,125412,196290]]];
for(let [m,start,goals] of rows){
 goals.forEach((goal,i)=>test(m,start+i,goal));
 const n=start+goals.length,N=m===1?2:m===2?n+2:2*n+2;
 let f=BigInt(N);for(let i=1;i<=n;i++)f*=BigInt(i);
 assert(f*f>BigInt((m+1)*(m+n))**BigInt(n),"variation at threshold");
 assert((n+1)**2>3*(m+1)*(m+n+1),"monotonicity");
}
console.log("155 PASS 19 spectral bounds, 3 large dimension tests");
