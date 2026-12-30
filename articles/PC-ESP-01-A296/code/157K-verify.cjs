"use strict";
// 157K. Sparse polynomials over Z and exact rational functions, no dependencies.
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
// x and y in the polynomial are the squares of standard normal variables.
const [r,x,y,w,b]=[0,1,2,3,4].map(variable);
const cube=x=>mul(x,x,x);
function moment(j){let v=1n;for(let a=1;a<=j;a++)v*=BigInt(2*a-1);return v;}
function avg([f,g]){
  for(const [k,c] of g){const a=k.split(",").map(Number);if(a[1]||a[2])throw Error("random denominator");}
  let out=constant(0);
  for(const [k,c] of f){
    const a=k.split(",").map(Number);
    const d=c*moment(a[1])*moment(a[2]);
    a[1]=a[2]=0;
    out=plus(out,new Map([[a.join(","),d]]));
  }
  return [out,g];
}
const tau2=mul(add(1,r),x),d=div(sub(mul(r,x),y),2),P2=add(x,y);
const P3overTau=sub(tau2,mul(3,d));
const P4=sub(sq(P2),mul(2,sq(d)));
const AoverTau=mul(div(2,3),sub(4,P3overTau));
eq("P2",sub(tau2,mul(2,d)),P2);
eq("P3 over tau",P3overTau,add(mul(sub(1,div(r,2)),x),mul(div(3,2),y)));
eq("z^2",avg(mul(div(-1,2),tau2)),mul(div(-1,2),add(1,r)));
eq("h*z",avg(mul(AoverTau,tau2)),div(mul(add(1,r),sub(mul(3,r),1)),3));
eq("E(P4-2 P2)",avg(sub(P4,mul(2,P2))),sub(add(div(5,2),r),mul(div(3,2),sq(r))));
eq("E(A^2/2)",avg(div(mul(sq(AoverTau),tau2),2)),div(mul(add(1,r),add(43,mul(-30,r),mul(15,sq(r)))),18));
eq("h^2",avg(sub(sub(P4,mul(2,P2)),div(mul(sq(AoverTau),tau2),2))),
    div(mul(add(1,r),add(2,mul(3,r),mul(-15,sq(r)))),18));
const ws=sq(w),s=div(sub(1,ws),add(1,ws)),P=mul(w,add(1,ws)),Q=add(2,mul(3,ws));
const a=div(mul(-1,add(1,ws)),add(1,w)),c=div(mul(2,P),3),e=div(mul(-1,P,Q),9);
eq("integrated z^2",div(sub(w,1),s),a);
eq("integrated h*z",div(mul(2,sub(w,cube(w))),mul(3,s)),c);
eq("integrated h^2",div(add(mul(-2,w),mul(-1,cube(w)),mul(3,w,sq(ws))),mul(9,s)),e);
const B=div(3,Q);
eq("stationarity",add(c,mul(2,e,B)),0);
eq("continuous optimizer",B,div(mul(3,add(1,s)),sub(5,s)));
eq("profile at optimum",add(a,mul(c,B),mul(e,sq(B))),
   mul(add(1,ws),sub(div(w,Q),div(1,add(1,w)))));
eq("deficit multiplied by pi",div(mul(-1,s,e),4),div(mul(s,sub(5,s),w),mul(18,sq(add(1,s)))));
eq("rank coefficient multiplied by pi",div(1,mul(4,sq(B))),div(sq(sub(5,s)),mul(36,sq(add(1,s)))));
eq("speed times sqrt(pi*k)",div(add(add(1,b),sub(5,b)),mul(6,sq(add(1,b)))),div(1,sq(add(1,b))));
console.log("157K PASS",count,"identities");