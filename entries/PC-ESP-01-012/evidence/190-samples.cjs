'use strict';
const assert=require('node:assert/strict');
const {cb,frame,state,pauli,exterior,report}=require('./186-frames.cjs');
const range=Array.from({length:8},(_,i)=>7-i);
const tests=[
 ['A0',range.map(i=>4*i+1)], ['Am',range.map(i=>2*i+1)],
 ['Am',range.map(i=>4*i+3)], ['A1',range.map(i=>i+1)],
 ['G',range.map(i=>2**i)], ['G',range.map(i=>3**i)],
 ['B',[9,9,3,3,3,3,1,1]], ['L',[24,24,6,6,3,3,2,2]],
 ['L',[24,24,8,8,2,2,1,1]], ['R',[14,14,12,12,9,9,2,2]],
 ['R',[11,11,10,10,9,9,1,1]], ['R',[12,12,12,12,9,9,2,2]],
 ['L',[12,12,9,9,8,8,6,6]], ['R',[2,2,2,2,2,2,1,1]],
 ['L',[1,1,1,1,1,1,1,1]]
];
const gcd=(a,b)=>b?gcd(b,a%b):a;
function frac(p,q){const z=gcd(p,q);return (p/z)+'/'+(q/z)}
function J(a,b){
 const s=a*a+b*b;
 return [s**4n+(a*a-b*b)**4n+(2n*a*b)**4n,2n*s**4n];
}
const details=[];
for(const [kind,a] of tests){
 assert.equal(a.length,8);
 assert(a.every((v,i)=>v>0&&Number.isSafeInteger(v)&&(!i||v<=a[i-1])));
 const w=a.map(BigInt);
 if(kind.startsWith('A')){
   const h=a[0]-a[1];assert(h>0&&a.every((v,i)=>v===a[7]+(7-i)*h));
   assert.equal(kind,2*a[7]<h?'A0':a[7]<h?'Am':'A1');
 }
 if(kind==='G')assert(a.every((v,i)=>v===a[6]**(7-i)));
 if(kind==='B')assert.deepStrictEqual(a,[a[2]**2,a[2]**2,a[2],a[2],a[2],a[2],1,1]);
 if(kind==='R'||kind==='L'){
   assert(a.every((v,i)=>v===a[i^1]));
   const d=a[0]*a[6]-a[2]*a[4];assert(kind==='L'?d>=0:d<=0);
 }
 const ideal=cb(a),norm=w.reduce((s,x)=>s+x*x,0n)**4n;
 if(kind==='G'||kind==='B'){
    const t=kind==='B'?[w[2],w[2],1n]:[w[6],w[6]**2n,w[6]**4n];
    let p=1n,q=1n;
    for(const z of t){const [n,d]=J(z,1n);p*=n;q*=d;}
    assert.equal(p*norm,ideal.bound*q);
 }
 if(['B','R','L'].includes(kind)){
   const t=a.filter((_,i)=>!(i&1)).map(BigInt);
   const n=t.reduce((s,x)=>s+x*x,0n)**4n;
   const p=7n*t.reduce((s,x)=>s+x**4n,0n)**2n-6n*t.reduce((s,x)=>s+x**8n,0n)+168n*t.reduce((s,x)=>s*x*x,1n);
   assert.equal(p*norm,n*ideal.bound);
   const u=frame(8,0);
   assert.equal(pauli(state(u,u,[a[0],a[2],a[4],a[6],0,0,0,0])),p);
 }
 const level=a[0]>200?1:2;
 for(const [n,l] of [[8,0],[16,0],[8,level],[16,level]]){
   const u=frame(n,l),t=state(u,u,a),v=pauli(t),factor=t.scale**8n;
   const {lin,quad}=exterior(t,state(u,u,a.map(x=>x*x)));
   const upper=ideal.invariant*factor+96n*quad+72n*lin;
   assert(v<=upper&&upper<=factor*ideal.bound);
   if(l===0){assert.equal(v,factor*ideal.bound);report.exactCB++;}
   if(v<factor*ideal.bound)report.strict++;
   report.paired++;
 }
 for(const [n,m] of [[8,16],[16,32]]){
    const t=state(frame(n,level),frame(m,level),a),v=pauli(t);
    assert(v<=ideal.bound*t.scale**8n);
    if(v<ideal.bound*t.scale**8n)report.strict++;
    report.rectangular++;
 }
 details.push({kind,a,purity:frac(ideal.bound,norm)});
 report.spectra++;
}
console.log(JSON.stringify({...report,rankFourComparisons:details.filter(x=>['B','R','L'].includes(x.kind)).length,details},null,2));
