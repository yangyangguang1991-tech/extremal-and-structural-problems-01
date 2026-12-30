"use strict";
// 157. Sparse polynomials over Z and exact rational functions, no dependencies.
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

let t=variable(0),p=variable(1),c=variable(2),e=variable(3),u=sub(c,e),x=add(p,u),H=sub(1,sq(t)),G=sub(c,t),N=add(mul(2,t),mul(-4,t,sq(t)),mul(-2,x),mul(2,u,sq(t))),P=add(sq(u),mul(-2,u,t),div(sub(mul(5,sq(t)),1),4));
let f=add(mul(P,sq(H)),mul(N,G,H),mul(sq(t),H,add(mul(-1,H),mul(2,t,G),mul(-1,sq(G)))));
const A=add(p,c),y=add(A,e);
const J0=sub(sub(sq(p),div(1,4)),mul(x,y)),J1=sub(sq(p),sq(sub(A,1)));
const J=add(J0,mul(2,A,t),mul(-1,add(sq(e),div(3,2)),sq(t)),mul(div(3,4),sq(sq(t))));
eq("equal shape potential", f,mul(H,J));
eq("endpoints and quartic",J,add(mul(J0,H),mul(J1,sq(t)),mul(2,A,t,sub(1,t)),mul(div(-3,4),sq(t),H)));
eq("first integrating factor exponent",add(p,1,div(sub(c,1),2)),div(add(p,A,1),2));
eq("J1",J1,mul(sub(1,c),add(-1,p,A)));
eq("end behavior",add(mul(2,A),mul(-1,add(sq(e),div(3,2))),div(3,4),J0),J1);
console.log("157R algebra PASS",count);
