"use strict";
// 157P. Sparse polynomials over Z and exact rational functions, no dependencies.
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
const [x,b,t,K,B]=[0,1,2,3,4].map(variable);
const positive=(label,v)=>{
 let [a,d]=rat(v),k=ztuple().join(",");
 if(a.size!==1||d.size!==1||!(a.get(k)*d.get(k)>0n))throw Error(label);
 count++;console.log("positive",label);
};
const p=div(1,2),u=sub(x,p),v=add(u,B),y=add(x,K,B),P=div(B,K),Q=div(sq(B),mul(2,K,x));
const N=(a,c)=>add(mul(2,t),mul(-4,t,sq(t)),mul(-2,a),mul(2,c,sq(t)));
eq("drift",sub(N(x,u),N(y,v)),mul(2,add(K,mul(B,sub(1,sq(t))))));
const potential=d=>add(sq(d),mul(-2,t,d),div(sub(mul(5,sq(t)),1),4));
eq("potential",sub(potential(v),potential(u)),mul(2,B,add(u,div(B,2),mul(-1,t))));
eq("B and v",add(P,mul(2,Q)),div(mul(B,add(v,p)),mul(K,x)));
eq("coth prefactor",div(sub(1,div(1,b)),sub(1,sq(b))),div(-1,mul(b,add(1,b))));
const A=add(mul(P,b),mul(Q,b,add(1,b)));
const h=add(mul(-1,div(x,mul(b,add(1,b))),add(K,mul(B,sq(b)))),mul(B,add(u,div(B,2),mul(-1,t))));
eq("scaled H terms",mul(div(mul(b,add(1,b)),mul(K,x)),h),
    sub(add(-1,A),div(mul(P,add(1,mul(2,t)),b,add(1,b)),mul(2,x))));
eq("error multiplier",div(add(K,mul(B,sq(b))),K),add(1,mul(P,sq(b))));
eq("small b denominator",mul(sq(t),t,add(3,div(mul(x,b),t))),mul(sq(t),add(mul(3,t),mul(x,b))));
eq("favorable rate",sub(mul(x,sub(x,b)),mul(2,b)),sub(sq(x),mul(add(2,x),b)));
// At x>=1024, log(2)<7/10. Check upper bounds at the endpoint,
// using the analytic monotonicities in the text.
const X=1024,U=div(7,10);
positive("ln(2) upper",sub(U,mul(2,add(div(1,3),mul(div(1,81),div(9,8))))));
positive("Mills comparison",sub(sq(X),mul(9,div(22,7),X+1)));
positive("log x bound",sub(div(X,100),mul(10,U)));
positive("sqrt qx coefficient",sub(div(9,4),mul(2,div(101,100))));
positive("upper B",sub(16,add(7,p)));
positive("upper log",sub(mul(4,X),add(1,48,mul(div(101,100),X))));
positive("q small",sub(32,27));
positive("v/sqrt q",sub(8,add(div(3,2),mul(div(101,100),6))));
positive("v/q",sub(sq(46),mul(64,32)));

positive("tail prefactor < 2^14",sub(2**14,mul(27,257)));
positive("14 log 2 < 0.01 x",sub(div(X,100),mul(14,U)));
positive("P+2Q",sub(div(152,100),div(3,2)));
positive("second coefficient order",sub(mul(div(7,5),sub(X,p)),add(48,mul(div(101,100),X),2)));
positive("left sign",sub(div(X,23),add(mul(4,7),10)));
positive("derivative of E1",sub(8,add(2,div(mul(81,19),400))));
positive("right sign",sub(mul(div(513,400),sub(1,div(3,X))),1));
positive("crossing",sub(mul(div(9,11),sub(div(4,5),div(9,2*X))),div(1,5)));
console.log("157P PASS",count);
