"""A separate enumeration for the small even moduli and the small odd multiples of three.

Run with standard Python 3.10 or later and Node.js 20 or later on PATH.
The JavaScript program reads no files. All weight and budget tests use integers.
"""
from fractions import Fraction as Q
import subprocess

# For v=(r/q)^2 the lower polynomial for sinc is 1-A*v+B*v^2.
lo,hi=Q(31415926,10**7),Q(31415927,10**7)
A,B,C=Q(329,200),Q(19,25),Q(7,3)
assert hi**2/6<A and lo**4*(Q(1,120)-hi**2/20160)>B
assert B-A*C+B*C/2<0
assert C-A+(B-A*C)/4+B*C/16>0
js=r"""
'use strict';
const assert=require('node:assert/strict');
const M=300000000;
function up(a,b){
  const v=Math.trunc((a+b-1)/b);
  assert(Number.isSafeInteger(a+b)&&(v-1)*b<a&&v*b>=a);
  return v;
}
function reciprocal(x,q) {
  let a=q,b=x,c=0,d=1;
  while(b){
    let j=Math.floor(a/b),r=a-j*b;
    a=b;b=r;r=c-j*d;c=d;d=r;
  }
  if(a!==1)return 0;
  let t=(c%q+q)%q;
  assert(x*t%q===1);
  return t;
}
function census(q,even) {
  const u=[],ix=[],w=[],price=Math.trunc(M/(5*q)),goal=even?285000000:M;
  for(let x=1;2*x<q;x++) {
    const t=reciprocal(x,q);
    if(!t) continue;
    ix[x]=t;u.push(x);
    w[x]=up(M,x)+up(7*M*x,3*q*q);
  }
  assert(price*5*q<=M&&(price+1)*5*q>M);
  function value(x,y){
    const t=ix[x]*y%q;
    return w[Math.min(t,q-t)];
  }
  const lists=[],margins=[];
  // Build by target, rank by the original value divided by the cost.
  for(let i=0;i<u.length;++i) {
    let x=u[i],v=[],sum=0;
    for(let j=0;j<i;++j){
      let y=u[j],a=value(x,y);
      if(a>price*y) {v.push(y);sum+=a-price*y;}
    }
    v.sort((y,z)=>value(x,z)*y-value(x,y)*z);
    lists[x]=v;margins[x]=sum;
  }
  const selected=[],answers=[];
  let nodes=0,depth=0;
  function deficit(x){
    let v=goal;
    for(const y of selected)if(y!==x)v-=value(x,y);
    return v;
  }
  function viable(x,bound,budget,loss){
    let need=loss-price*budget;
    if(need<=0)return true;
    if(need>margins[x])return false;
    for(const y of lists[x]){
      if(y>bound)continue;
      let a=value(x,y)-price*y;
      if(budget<y)return budget*a>=y*need;
      budget-=y;need-=a;
      if(need<=0)return true;
    }
    return false;
  }
  function visit(last,cash){
    ++nodes;depth=Math.max(depth,selected.length);
    const gaps=selected.map(deficit);
    if(selected.length>=3&&gaps.every(a=>a<=0))answers.push([...selected].reverse());
    let j=last;
    while(j>=0&&u[j]>cash)--j;
    // Binary search over the cap available to every existing row.
    let first=0;
    if(!even&&gaps.length){
      let end=j+1;
      while(first<end){
        let h=(first+end)>>1;
        if(selected.every((x,k)=>viable(x,u[h],cash,gaps[k])))end=h;
        else first=h+1;
      }
    }
    for(let i=first;i<=j;++i){
      let x=u[i],b=cash-x;
      if(!viable(x,x-1,b,deficit(x)))continue;
      selected.push(x);
      visit(i-1,b);
      selected.pop();
    }
  }
  visit(u.length-1,q);
  return [answers,nodes,depth];
}
for(const even of [true,false]){
  let cases=0,deep=0,total=0,hits=0;
  for(let q=even?8:9;q<=4096;q+=even?2:6) {
    let [a,n,m]=census(q,even);
    ++cases;total+=n;deep=Math.max(deep,m);
    if(even)assert(m<=2);
    if(a.length){
      assert(!even&&a.length===1);
      let k=a[0].length;
      assert(q===2**k+1||q===2**k-1);
      let orbit=Array.from({length:k},(_,j)=>Math.min(2**j,q-2**j)).sort((a,b)=>a-b);
      assert.deepStrictEqual(a[0],orbit);
      ++hits;
      console.log("Orbit",q,k);
    }
  }
  console.log(even?"Even":"Odd",cases,"nodes",total,"depth",deep,"orbits",hits);
}
"""
subprocess.run(["node","-"],input=js.encode("ascii"),check=True)
