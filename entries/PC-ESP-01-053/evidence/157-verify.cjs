"use strict";
// 157. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [p,q,x,t,y]=[0,1,2,3,4].map(variable);
// p and q are shapes. x and y here stand for coefficient scales.
const B=add(mul(p,x),mul(q,y)),V0=add(mul(p,sq(x)),mul(q,sq(y)));
eq("compressed Hessian trace",sub(add(div(1,x),div(1,y)),div(add(p,q),B)),div(V0,mul(x,y,B)));
const R=u=>div(1,add(1,mul(u,t)));
eq("two distinct exponentials",div(sub(mul(x,R(x)),mul(y,R(y))),sub(x,y)),mul(R(x),R(y)));
eq("splitting the smaller group",sq(R(y)),mul(R(x),R(y),add(div(x,y),mul(sub(1,div(x,y)),R(y)))));
eq("mixed derivative identity",1,mul(R(x),R(y),add(1,mul(add(x,y),t),mul(x,y,sq(t)))));
// x is the smaller scale relative to the larger scale, t is the mode.
const A=add(p,mul(q,x)),V=add(p,mul(q,sq(x))),T=sub(t,A);
const k=div(mul(sub(1,x),t),x),mu=div(sub(add(p,q,1),t),k);
const Hp=sub(mul(add(k,t),mu),add(q,1));
eq("tilted Beta derivative",Hp,div(sub(add(A,x),t),sub(1,x)));
eq("implicit denominator",sub(1,mul(Hp,div(sub(1,x),x))),div(T,x));
eq("mode derivative",div(mul(-1,t,Hp),mul(sq(x),sub(1,mul(Hp,div(sub(1,x),x))))),div(mul(t,sub(T,x)),mul(x,sub(1,x),T)));
const G=div(mul(x,A),V);
const Gp=div(sub(mul(add(A,mul(q,x)),V),mul(2,q,sq(x),A)),sq(V));
const MpCross=div(mul(add(A,G),sub(G,x)),mul(x,sub(1,x),G));
eq("derivative at a crossing",sub(sub(MpCross,q),Gp),div(mul(A,sub(mul(q,sq(x)),p)),sq(V)));
const r=add(p,q);
const Mp1=div(mul(add(r,1),add(q,1)),add(r,2));
eq("derivative at unit ratio",sub(sub(Mp1,q),div(p,r)),div(sub(q,p),mul(r,add(r,2))));
// Power expansion after x_p = z + u*(z^2-1)/3 + O(u^2).
const oneThird=div(1,3);
eq("fixed quantile first correction",sub(div(mul(t,sq(t)),3),mul(t,div(sub(sq(t),1),3))),mul(t,oneThird));
eq("joint quadratic correction",add(mul(div(-1,2),sq(sub(t,div(x,3)))),mul(div(-1,12),sq(x))),
  add(mul(div(-3,10),sq(t)),mul(div(-5,36),sq(sub(x,mul(div(6,5),t))))));
eq("rank coefficient before division by pi",div(1,sq(div(6,5))),div(25,36));
eq("profile correction",mul(2,2,div(3,10)),div(6,5));
console.log("157 PASS",count,"polynomial identities");
