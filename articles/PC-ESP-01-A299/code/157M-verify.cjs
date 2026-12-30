"use strict";
// 157M. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [a,x,d,e,v]=[0,1,2,3,4].map(variable);
const p=add(x,d),A=sq(a),B=sub(1,A),M=mul(A,B);
const N=add(mul(2,a),mul(-4,a,A),mul(-2,x),mul(-2,d,A));
const P=add(sq(d),mul(2,d,a),div(sub(mul(5,A),1),4));
const L=add(div(-1,mul(2,a)),div(x,A),div(p,B));
const Lp=add(div(1,mul(2,A)),div(mul(-2,x),mul(a,A)),div(mul(2,p,a),sq(B)));
const C=add(div(-1,mul(a,B)),div(2,a),div(mul(-1,a),B));
const T=div(add(div(mul(sq(x),B),A),sq(p)),mul(A,sq(B)));
eq("Bessel first derivative",mul(M,sub(C,mul(2,L))),N);
eq("Bessel potential",mul(M,sub(sub(sub(sq(L),Lp),mul(C,L)),T)),mul(-1,P));
const qx=add(x,v),qd=add(d,mul(e,v)),C0=div(add(qd,d),2);
const Nq=add(mul(2,a),mul(-4,a,A),mul(-2,qx),mul(-2,qd,A));
const Pq=add(sq(qd),mul(2,qd,a),div(sub(mul(5,A),1),4));
const H=add(1,mul(e,A)),G=div(mul(e,add(a,C0)),H);
eq("difference of drift",sub(N,Nq),mul(2,v,H));
eq("difference of potential",sub(Pq,P),mul(2,v,H,G));
const Gp=div(sub(e,mul(2,a,e,G)),H);
eq("derivative of comparison",Gp,div(mul(e,sub(1,mul(e,a,add(a,mul(2,C0))))),sq(H)));
const d0=div(27,100);
eq("endpoint derivative polynomial",
  sub(sub(div(mul(d,sub(1,d)),2),div(1,12)),mul(2,sub(div(1,2),d),sub(d,d0))),
  add(mul(div(3,2),sq(d)),mul(div(-26,25),d),div(14,75)));
const verify=(label,v)=>{const [x,y]=rat(v);if(x.size!==1||y.size!==1||[...x.values()][0]*[...y.values()][0]<=0n)throw Error(label);count++;console.log("positive",label);};
verify("positive minimum",sub(div(14,75),div(sq(div(26,25)),6)));
const m=div(23,100),m2=sq(m),m3=mul(m2,m);
const t=add(1,mul(div(-1,3),m),div(m2,10),mul(div(-1,42),m3));
verify("median p=1/2",sub(mul(16,m,sq(t)),div(22,7)));
verify("endpoint p=1/2 to 1",sub(mul(2,add(1,mul(-2,m),mul(2,m2),mul(div(-4,3),m3))),mul(div(22,7),div(7,20))));
verify("ln2 lower",sub(mul(2,add(div(1,3),div(1,81),div(1,1215))),div(693,1000)));
verify("ln2 upper",sub(div(7,10),mul(2,add(div(1,3),mul(div(1,81),div(9,8))))));
verify("small slope",sub(div(2,25),div(37,463)));
verify("slope times p",sub(div(3,20),mul(2,sub(div(1,3),d0),div(27,25))));
const E=div(2,25);
verify("drift sign",sub(div(5,2),add(mul(div(40,3),div(4,3),E),mul(div(8,3),E),mul(2,E),mul(div(28,3),sq(E)))));
verify("constant",sub(mul(2,d0),mul(2,div(3,20))));
verify("endpoint of drift",sub(1,mul(2,add(div(3,20),E),div(4,3))));
console.log("157M PASS",count);