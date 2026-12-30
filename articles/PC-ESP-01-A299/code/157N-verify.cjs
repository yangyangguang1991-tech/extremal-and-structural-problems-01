"use strict";
// 157N. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [r,x,z,d,u]=[0,1,2,3,4].map(variable);
eq("frequency trace",sub(sq(x),div(sub(mul(sub(1,r),sq(x)),sq(z)),2)),div(add(mul(add(1,r),sq(x)),sq(z)),2));
eq("general threshold derivative",mul(2,sub(sub(sub(4,sq(z)),mul(sub(1,div(r,2)),sub(3,mul(add(1,r),sq(z))))),div(3,2))),
    add(mul(3,r),-1,mul(r,sub(1,r),sq(z))));
eq("derivative of primitive",sub(sub(mul(3,sq(u)),1),mul(u,sub(mul(sq(u),u),u),sq(z))),
   add(mul(3,sq(u)),-1,mul(sq(u),sub(1,sq(u)),sq(z))));
eq("normalization",mul(div(sub(1,sq(u)),add(1,sq(u))),u,add(1,sq(u))),mul(u,sub(1,sq(u))));
eq("Bessel identity",add(sub(sq(r),sq(x)),sq(add(x,d)),mul(-1,sq(sub(r,d))),mul(-1,div(sub(sq(r),sq(x)),r))),
   add(mul(2,x,d),mul(sub(mul(2,d),1),r),div(sq(x),r)));
eq("initial sign",add(mul(2,x,d),mul(sub(mul(2,d),1),x),x),mul(4,x,d));
eq("zero coefficient",div(sq(5),36),div(25,36));
eq("one coefficient",div(sq(4),mul(36,4)),div(1,9));
console.log("157N PASS",count,"identities");