"use strict";
// 157D. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [a,b,d,s,t]=[0,1,2,3,4].map(variable);
// For formal z=i*t and w=i*u, the pair determinant is
// (1-2*a*z)(1-2*a*w)-4*a^2*s*z*w.
const z=b,w=d;
eq("joint determinant",sub(mul(sub(1,mul(2,a,z)),sub(1,mul(2,a,w))),mul(4,s,sq(a),z,w)),
  add(1,mul(-2,a,add(z,w)),mul(4,sub(1,s),sq(a),z,w)));
eq("quadratic trace",sub(sq(add(z,w)),mul(2,sub(1,s),z,w)),add(sq(z),sq(w),mul(2,s,z,w)));
const ell=(j)=>div(2**(j-1),j);
eq("third log coefficient",ell(3),div(4,3));
eq("fourth log coefficient",ell(4),2);
eq("real coefficient from square",div(mul(-1,sq(ell(3))),2),div(-8,9));
eq("positive part correction",mul(3,div(sq(ell(3)),2)),div(8,3));
eq("worst signed skewness",sub(ell(4),mul(3,div(sq(ell(3)),4))),div(2,3));
// Derivatives in s of two factors (d_i+4*s*l_i^2*t*u)^(-1/2).
const d1=add(d,mul(4,s,sq(a),t)),d2=add(1,mul(4,s,sq(b),t));
const l1=div(sq(a),d1),l2=div(sq(b),d2);
eq("two factor second derivative",mul(sq(t),add(mul(12,add(sq(l1),sq(l2))),mul(8,l1,l2))),
  mul(sq(t),add(mul(4,sq(add(l1,l2))),mul(8,add(sq(l1),sq(l2))))));
eq("conditional centered variance",add(sq(sub(1,s)),mul(2,s,sub(1,s))),sub(1,sq(s)));
const den=sub(1,mul(2,t,sub(1,s),a));
eq("noncentral residual",sub(div(mul(t,s,a,b),den),mul(t,s,a,b)),div(mul(2,sq(t),s,sub(1,s),sq(a),b),den));
// a=phi0, b=F, d=D, t=I_s.
eq("combined loss",sub(mul(s,sub(sq(a),sq(sub(b,d)))),mul(2,sub(mul(s,a,d),t))),
    add(mul(s,sub(a,b),sub(add(a,b),mul(2,d))),mul(2,t),mul(-1,s,sq(d))));
console.log("157D PASS",count,"identities");