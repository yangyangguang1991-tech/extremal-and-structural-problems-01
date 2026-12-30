"use strict";
// 158. Sparse polynomials over Z and exact rational functions, no dependencies.
// Exponent tuples index the coefficients. All denominators are formal and nonzero.
const dim=4;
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

const [S,v,r,q]=[0,1,2,3].map(variable),t=sq(v),delta=mul(r,v),w=sub(1,sq(delta));
const a=div(mul(S,sub(1,v)),2),b=div(mul(S,add(1,v)),2),M=mul(q,a,b);
const l=x=>add(1,div(M,sq(x))),g=x=>sub(x,div(M,x));
const x=div(sub(1,delta),2),y=div(add(1,delta),2),z=div(mul(S,add(sub(1,q),mul(add(1,q),delta,v))),2);
eq("Z",z,add(mul(x,g(a)),mul(y,g(b))));
const E=sub(mul(sq(y),l(b)),mul(sq(x),l(a)));
const Zp=add(E,div(mul(w,z,S,v,add(1,q)),2));
eq("Z derivative",Zp,add(E,div(mul(w,z,sub(g(b),g(a))),2)));
const cube=x=>mul(sq(x),x),U=mul(sub(1,t),S,z);
const W=add(mul(3,w,z,E),mul(4,M,sub(div(sq(sq(x)),cube(a)),div(sq(sq(y)),cube(b)))),mul(-4,delta,w,cube(z)),mul(4,w,z,Zp));
const A=mul(2,w,sub(mul(add(1,q),sub(1,mul(2,sq(r),t))),mul(r,sub(1,q))));
const B=mul(7,w,sub(mul(r,sub(1,t)),mul(q,sub(1,r),sub(1,mul(r,t)))));
const C=mul(q,add(3,mul(-4,r),mul(t,add(1,mul(-12,r),mul(18,sq(r)),mul(-4,r,sq(r)))),mul(sq(t),sq(r),add(6,mul(-12,r),mul(3,sq(r)))),mul(t,sq(t),sq(sq(r)))));
eq("curvature derivative",mul(S,sq(sub(1,t)),W),mul(v,add(mul(A,sq(U)),mul(B,U),C)));
console.log("158 identities PASS",count);
