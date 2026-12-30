"use strict";
// 158B. Sparse polynomials over Z and exact rational functions, no dependencies.
// Exponent tuples index the coefficients. All denominators are formal and nonzero.
const dim=6;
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

const [x,s,u,v,E,F]=[0,1,2,3,4,5].map(variable),y=mul(-1,x),D=sub(1,sq(s));
function pow(a,n){let z=1;for(let i=0;i<n;i++)z=mul(z,a);return z;}
const a=x=>sub(sq(x),1),b=x=>mul(x,sub(sq(x),7));
const A=add(mul(a(x),u),mul(a(y),v)),B=add(mul(b(x),u),mul(b(y),v));
const P3=add(pow(u,3),pow(v,3),mul(3,s,u,v,add(u,v)));
const P4=add(pow(u,4),pow(v,4),mul(4,s,u,v,add(sq(u),sq(v))),mul(add(mul(4,s),mul(2,sq(s))),sq(u),sq(v)));
const L1=mul(2,sub(A,P3)),L2=add(mul(2,B),mul(4,sq(sub(A,P3))),mul(18,P4));
// Scaled derivatives D^(i+j)*G_{i,j}/density, E and F = D * first derivatives / density.
function g(i,j){
  if(i===0&&j===0)return 1;
  if(i===0)return add(mul(sub(mul(s,x),y),g(0,j-1)),j<2?0:mul(1-j,D,g(0,j-2)));
  return add(mul(sub(mul(s,y),x),g(i-1,j)),i<2?0:mul(1-i,D,g(i-2,j)),j<1?0:mul(j,s,D,g(i-1,j-1)));
}
function G(i,j){
  if(i>=1&&j>=1)return mul(sq(D),g(i-1,j-1));
  if(i===0&&j===1)return F;
  if(i===1&&j===0)return E;
  if(i>1)return add(mul(-1,x,D,G(i-1,0)),i===2?0:mul(2-i,sq(D),G(i-2,0)),mul(-1,s,G(i-1,1)));
  if(j>1)return add(mul(-1,y,D,G(0,j-1)),j===2?0:mul(2-j,sq(D),G(0,j-2)),mul(-1,s,G(1,j-1)));
  throw Error("missing G");
}
function action([f,d],order){
  let out=0;
  for(const [tuple,c] of f){
    const e=tuple.split(',').map(Number),i=e[2],j=e[3];e[2]=e[3]=0;
    const mono=[new Map([[e.join(','),c]]),d];
    out=add(out,mul(mono,G(i,j),pow(D,order-i-j)));
  }
  return out;
}
eq("first order vanishes",action(L1,3),0);
const result=action(L2,6);
const kappa=add(sub(5,s),mul(add(1,s),sq(x)));
eq("second order",result,mul(-4,s,pow(sub(1,s),7),pow(add(1,s),4),kappa));
// Univariate inverse quantile from the same expansion.
function herm(n){
  if(n===0)return 1;
  if(n===1)return x;
  return sub(mul(x,herm(n-1)),mul(n-1,herm(n-2)));
}
eq("quantile order one",a(x),herm(2));
eq("quantile order two",add(mul(-2,b(x)),mul(4,x,sq(a(x))),mul(-8,a(x),herm(3)),mul(18,herm(3)),mul(4,herm(5))),0);
eq("switch slope numerator",sub(mul(sub(sq(x),1),add(1,s)),kappa),-6);
eq("scalar root",mul(2,div(mul(-2,sub(1,s),kappa),mul(9,sq(add(1,s)))),div(mul(3,add(1,s)),kappa)),div(mul(-4,sub(1,s)),mul(3,add(1,s))));
console.log("158B PASS",count);