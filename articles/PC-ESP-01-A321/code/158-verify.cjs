"use strict";
// 158. Sparse polynomials over Z and exact rational functions, no dependencies.
// Exponent tuples index the coefficients. All denominators are formal and nonzero.
const dim=3;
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

const r=variable(0),t=variable(1),q=variable(2);
const w=sub(1,mul(sq(r),t)),b=sub(1,t);
const A=mul(2,w,sub(mul(add(1,q),sub(1,mul(2,sq(r),t))),mul(r,sub(1,q))));
const B=mul(7,w,sub(mul(r,b),mul(q,sub(1,r),sub(1,mul(r,t)))));
const C=mul(q,add(3,mul(-4,r),mul(t,add(1,mul(-12,r),mul(18,sq(r)),mul(-4,r,sq(r)))),mul(sq(t),sq(r),add(6,mul(-12,r),mul(3,sq(r)))),mul(t,sq(t),sq(sq(r)))));
const V=mul(r,b),feasible=sub(mul(25,t,sq(r)),4);
const tasks=[[C,add(mul(4,C),B)],[sub(mul(4,A,C),sq(B))],[add(mul(2,A,V),B),add(mul(A,sq(V)),mul(B,V),C)]];
function positive(f,degrees){
  if([...f.values()].some(x=>x<0n))return false;
  for(let i of [0,degrees[0]])for(let j of [0,degrees[1]])for(let k of [0,degrees[2]])if(!f.has([i,j,k].join(",")))return false;
  return true;
}
function choose(n,k){
  let c=1n;
  for(let j=1;j<=k;j++)c=c*BigInt(n+1-j)/BigInt(j);
  return c;
}
// Substitute x=(lo+hi*X)/(den*(1+X)) independently in each variable.
// Return numerator coefficients after clearing positive denominators.
function cert(poly,box){
  let f=poly[0],degrees=[];
  for(let i=0;i<3;i++){
    const [lo,hi,den]=box[i];
    const n=Math.max(...[...f.keys()].map(k=>Number(k.split(",")[i])));
    degrees.push(n);
    let g=new Map();
    for(let [key,c] of f){
      let e=key.split(",").map(Number),j=e[i];
      let mult=c*den**BigInt(n-j);
      for(let l=0;l<=j;l++)for(let o=0;o<=n-j;o++){
        const k=l+o;e[i]=k;
        const t=keyFor(e),v=mult*choose(j,l)*lo**BigInt(j-l)*hi**BigInt(l)*choose(n-j,o)+(g.get(t)||0n);
        if(v===0n)g.delete(t);else g.set(t,v);
      }
    }
    f=g;
  }
  return positive(f,degrees);
}
const keyFor=e=>e.join(",");
let nodes=0,leaves=0,maxDepth=0,ignored=0;
function verify(task,box,level){
  nodes++;maxDepth=Math.max(level,maxDepth);
  if(cert(feasible,box)){leaves++;ignored++;return;}
  if(tasks[task].every(p=>cert(p,box))){leaves++;return;}
  if(level>26)throw Error("box not certified "+task+" "+box);
  let j=level%3;
  const [a,b,d]=box[j];
  for(let s of [[2n*a,a+b,d*2n],[a+b,2n*b,d*2n]]){
    const next=box.slice();next[j]=s;
    verify(task,next,level+1);
  }
}
const cuts=[0n,4n,11n,20n];
for(let j=0;j<3;j++)verify(j,[[cuts[j],cuts[j+1],20n],[0n,1n,1n],[7n,10n,10n]],0);
console.log("158 PASS",{nodes,leaves,ignored,maxDepth});