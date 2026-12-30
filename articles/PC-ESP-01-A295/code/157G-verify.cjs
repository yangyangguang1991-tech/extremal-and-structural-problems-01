"use strict";
// 157G. Sparse polynomials over Z and exact rational functions, no dependencies.
// Exponent tuples index the coefficients. All denominators are formal and nonzero.
const dim=5;
const ztuple=()=>Array(dim).fill(0);
const constant=c=>c===0?new Map():new Map([[ztuple().join(","),BigInt(c)]]);
function variable(i){
  const e=ztuple();e[i]=1;
  return [new Map([[e.join(","),1n]]),constant(1)];
}
function plus(a,b){
  const c=new Map(a);
  for(const [k,v] of b){
    const s=v+(c.get(k)||0n);
    if(s===0n)c.delete(k);else c.set(k,s);
  }
  return c;
}
function times(a,b){
  const c=new Map();
  for(const [i,x] of a){
    const u=i.split(",").map(Number);
    for(const [j,y] of b){
      const k=j.split(",").map((v,t)=>u[t]+Number(v)).join(",");
      const s=x*y+(c.get(k)||0n);
      if(s===0n)c.delete(k);else c.set(k,s);
    }
  }
  return c;
}
const rat=a=>Array.isArray(a)?a:[constant(a),constant(1)];
function add(...v){
  return v.map(rat).reduce(([a,b],[c,d])=>[plus(times(a,d),times(b,c)),times(b,d)]);
}
function mul(...v){
  return v.map(rat).reduce(([a,b],[c,d])=>[times(a,c),times(b,d)]);
}
const sub=(a,b)=>add(a,mul(-1,b));
function div(a,b){
  const [x,y]=rat(b);
  if(x.size===0)throw Error("zero denominator");
  return mul(a,[y,x]);
}
const sq=a=>mul(a,a);
let count=0;
function eq(label,a,b){
  const [r,s]=sub(a,b);
  if(r.size||!s.size)throw Error(label+" failed, terms "+r.size);
  count++; console.log("OK",label);
}
const [q,t,c,s,y]=[0,1,2,3,4].map(variable);
const B=sub(sq(q),sq(t)), K=div(mul(2,t,sq(t)),B);
eq("log density ratio",sub(2,mul(sub(q,1),add(div(1,add(q,t)),div(1,sub(q,t))))),
   div(mul(2,sub(q,sq(t))),B));
eq("d w / d log t",mul(t,sub(mul(q,add(div(1,add(q,t)),div(1,sub(q,t)))),2)),K);
const logK=div(sub(mul(3,sq(q)),sq(t)),B);
eq("d log K / d log t",add(3,div(mul(2,sq(t)),B)),logK);
eq("slope of log h",mul(t,sub(div(q,add(q,t)),1)),div(mul(-1,sq(t)),add(q,t)));
const r=div(sq(t),sq(q));
eq("exponential sign threshold",div(K,logK),mul(t,sub(1,div(sub(1,r),sub(1,div(r,3))))));
eq("series difference",sub(div(sub(1,c),s),div(2,add(mul(2,s),1))),
   div(sub(1,mul(c,add(mul(2,s),1))),mul(s,add(mul(2,s),1))));
eq("kernel ratio",div(sub(s,y),sub(t,y)),add(1,div(sub(s,t),sub(t,y))));
eq("derivative of H/t",sub(div(y,t),div(add(y,mul(t,c)),t)),mul(-1,c));
let good=0;
for(let j=1n;j<=1200n;j++){
 let left=2n*j*3n**j;
 let right=(3n**j-1n)*(2n*j+1n);
 if(left>right || (j>1n&&left===right))throw Error("series");
 good++;
}
let ratios=0;
for(let a=1;a<=40;a++)for(let b=a+1;b<=40;b++)for(let x=-40;x<a;x++){
  let diff=(b-x)*a-b*(a-x);
  if(Math.sign(diff)!==Math.sign(x))throw Error("ratio relative to 0");
  ratios++;
}
console.log("157G PASS",count,"identities,",good,"series terms,",ratios,"ratio tests");
