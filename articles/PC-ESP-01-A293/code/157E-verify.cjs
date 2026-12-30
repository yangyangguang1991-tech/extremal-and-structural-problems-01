"use strict";
// 157E. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [b,x,y,s,z]=[0,1,2,3,4].map(variable);
// x=S3, y=S4, b=1/sqrt(2n), n*b^2=1/2.
const L=sub(y,div(sq(b),2)),V=sub(y,mul(2,sq(x))),h=sub(x,div(b,2));
eq("squared coefficients",add(y,mul(-1,sq(b)),div(sq(b),2)),L);
eq("weighted variance",add(y,mul(-4,sq(x)),mul(2,sq(x))),V);
eq("cubic change",mul(2,sub(sq(x),div(sq(b),4))),sub(L,V));
eq("weighted second moment",add(mul(2,y),mul(-4,b,x),sq(b)),sub(mul(2,L),mul(4,b,h)));
eq("coordinate coercivity",add(sq(s),sq(add(s,b))),add(mul(2,sq(add(s,div(b,2)))),div(sq(b),2)));
eq("median square",add(div(sq(z),2),mul(div(4,3),x,z)),
   sub(div(sq(add(z,mul(div(4,3),x))),2),mul(div(8,9),sq(x))));
eq("skewness coefficient",sub(div(8,3),div(8,9)),div(16,9));
eq("two losses",sub(mul(2,L),mul(div(16,9),sub(sq(x),div(sq(b),4)))),
   add(mul(div(10,9),L),mul(div(8,9),V)));
eq("shifted mean",add(mul(s,x),mul(s,sub(z,x))),mul(s,z));
eq("conditional projection",sub(mul(x,z),add(mul(y,b),mul(s,sub(z,b)))),
   add(mul(sub(x,y),z),mul(sub(y,s),sub(z,b))));
// t represents i times the real frequency.
const t=y,d=sub(1,mul(2,t,sub(1,s),b));
eq("radial log derivative",add(mul(t,s),div(mul(2,sq(t),s,sub(1,s),b),d)),div(mul(t,s),d));
eq("matrix projection",add(mul(sub(x,b),sub(x,b)),sq(y)),sub(add(sq(x),sq(b),sq(y)),mul(2,b,x)));
console.log("157E PASS",count,"identities");