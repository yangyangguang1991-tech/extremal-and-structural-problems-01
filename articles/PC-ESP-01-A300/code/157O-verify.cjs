"use strict";
// 157O. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [p,x,t,L,f]=[0,1,2,3,4].map(variable);
const d=sub(p,x), tt=sq(t);
function D(t) {
 const M=mul(sq(t),sub(1,sq(t))),N=add(mul(2,t),mul(-4,t,sq(t)),mul(-2,x),mul(-2,d,sq(t)));
 const P=add(sq(d),mul(2,d,t),div(sub(mul(5,sq(t)),1),4));
 return sub(add(P,mul(N,L)),mul(M,sq(L)));
}
eq("T T''",mul(x,f,div(-1,mul(f,p))),div(mul(-1,x),p));
eq("I I''",sub(mul(-1,div(1,2)),div(sub(p,div(1,2)),mul(2,x))),div(sub(div(1,2),add(p,x)),mul(2,x)));
eq("quartic",D(t),add(sq(d),div(-1,4),mul(-2,x,L),mul(2,t,add(d,L)),
    mul(tt,add(div(5,4),mul(-2,d,L),mul(-1,sq(L)))),mul(-4,L,t,tt),mul(sq(L),sq(tt))));
eq("right end",D(1),sub(sq(add(d,1)),mul(2,L,add(p,1))));
eq("right derivative",add(mul(2,add(d,L)),div(5,2),mul(-4,d,L),mul(-2,sq(L)),mul(-12,L),mul(4,sq(L))),
   add(div(5,2),mul(2,sq(L)),mul(-10,L),mul(sub(2,mul(4,L)),d)));
const m=add(p,1);
eq("density ratio derivative",add(div(sub(p,1),x),-1,div(sub(x,m),m)),
   div(sub(sq(sub(x,m)),mul(2,m)),mul(x,m)));
eq("series threshold",sub(mul(6,x),mul(2,add(x,2))),mul(4,sub(x,1)));
for(let n=1;n<=5000;n++)if(6*n<2*(n+2))throw Error("series");
console.log("157O PASS",count,"identities, 5000 series tests");