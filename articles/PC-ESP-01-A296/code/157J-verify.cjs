"use strict";
// 157J. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [h,w,s,t,x]=[0,1,2,3,4].map(variable);
// t in the conditional characteristic function denotes i times the frequency.
const d=sub(1,mul(2,h,t,sub(1,s)));
const rate=div(mul(s,add(1,mul(2,h,w))),mul(4,sq(h),sub(1,s)));
const shift=mul(-1,div(mul(s,t),mul(2,h)));
eq("Poisson mixture conditional exponent",
   add(shift,mul(rate,sub(div(1,d),1))),
   add(mul(t,s,w),div(mul(2,sq(t),s,sub(1,s),add(div(1,2),mul(h,w))),d)));
const d0=sub(1,mul(2,h,t));
eq("derivative at zero",
   add(div(mul(-1,sq(t)),d0),mul(t,x),div(mul(sq(t),add(1,mul(2,h,w))),d0)),
   mul(t,add(div(w,d0),sub(x,w))));
eq("centered second moment",sub(add(x,sq(h)),sq(h)),x);
eq("first quantile expansion",add(mul(-1,sq(sub(x,mul(div(2,3),h)))),mul(div(-2,3),sq(h))),
   add(mul(-1,sq(x)),mul(div(4,3),h,x),mul(div(-10,9),sq(h))));
eq("optimal coefficient",div(div(4,3),div(20,9)),div(3,5));
eq("zero correlation rank constant",div(1,mul(4,sq(div(3,5)))),div(25,36));
eq("large coefficient count",add(1,mul(-1,sq(x)),mul(2,sq(x),sub(x,1))),
   mul(sq(sub(x,1)),add(mul(2,x),1)));
// On x<=1/2, 10(1-x)^2 - (3-2x) = 10(1/2-x)^2 + 8(1/2-x) + 1/2.
const a=sub(div(1,2),x);
eq("small coefficient bound",sub(mul(10,sq(sub(x,1))),sub(3,mul(2,x))),
   add(mul(10,sq(a)),mul(8,a),div(1,2)));
// On x>1/2, 10 x^2 - (2 x+1) = 10(x-1/2)^2 + 8(x-1/2) + 1/2.
eq("large coefficient bound",sub(mul(10,sq(x)),add(1,mul(2,x))),
   add(mul(10,sq(a)),mul(-8,a),div(1,2)));
let checked=0;
for(let i=-100;i<=100;i++)for(let j=1;j<=55;j++){
 const v=(i*2>j?j**3:0)-i*i*j+2*i*i*(i-j);
 if(Math.abs(v)*j>10*i*i*(i-j)**2)throw Error("rounding");
 checked++;
}
console.log("157J PASS",count,"identities,",checked,"counts");