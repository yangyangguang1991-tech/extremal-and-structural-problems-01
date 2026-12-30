"use strict";
// Integer polynomial certificates for 155F. No imports or floating point.
function asPoly(t){return Array.isArray(t)?t:[BigInt(t)];}
function sum(...xs){
  const a=[];
  for(const x of xs)asPoly(x).forEach((v,i)=>{a[i]=(a[i]||0n)+v;});
  return a;
}
function product(...xs){
  let a=[1n];
  for(const x of xs) {
    const b=asPoly(x),c=Array(a.length+b.length-1).fill(0n);
    for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];
    a=c;
  }
  return a;
}
function positive(name,p){
  if(p[0]<=0n||p.some(a=>a<0n))throw Error("Nonpositive certificate "+name);
  console.log(name,p.join(", "));
}
const m=product,s=sum,q=x=>m(x,x);
let d=[3n,1n];
positive("real, x = d-3",s(
  m(12,d,d,d,s(d,2),s(d,4),s(d,-2)),
  m(-1,s(d,-1),q(s(m(3,d,s(d,4)),m(4,s(d,-2)))))));
d=[2n,1n];
const D=m(s(d,2),s(d,3)),E=s(d,5);
positive("CR, x = d-2",s(
  m(96,s(d,-1),q(q(d)),q(E),E),
  m(-120,q(d),D,q(E)),m(-45,q(D))));
console.log("155F PASS both strict inequalities for the whole dimension ranges.");
