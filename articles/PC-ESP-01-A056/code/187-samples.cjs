'use strict';
// Additional finite tests in dimension 8 and in larger embeddings.
// The analytic argument and dual certificates do not rely on these tests.
const assert=require('node:assert/strict');
const {cb,frame,pauli,state,exterior,report}=require('./186-frames.cjs');
const spectra=[[17,16,15,14,13,12,11,10],[18,16,14,13,12,11,10,9],
 [21,17,16,15,14,12,11,9],[20,19,18,17,15,14,12,10],
 [29,28,27,24,20,19,17,14],[12,11,10,9,8,7,6,5],
 [21,20,19,18,17,16,15,5],[14,13,12,11,10,9,8,7],
 [13,12,11,10,9,8,7,6],[7,7,7,7,7,7,7,1]];
function gcd(a,b){return b?gcd(b,a%b):a}
const fraction=(a,b)=>{const g=gcd(a,b);return (a/g)+'/'+(b/g)};
const details=[];
for(const a of spectra){
 assert.equal(a.length,8);
 assert(a.every((x,i)=>Number.isSafeInteger(x)&&x>0&&(!i||x<=a[i-1])));
 const prod=x=>x.reduce((s,t)=>s*BigInt(t),1n);
 const V=prod(a.slice(0,4)),W=prod(a.slice(4));
 assert(7n*V<=51n*W); // 51/7 < sum_{k=0}^6 2^k/k! < e^2
 const H=cb(a),norm=BigInt(a.reduce((s,t)=>s+t*t,0))**4n;
 details.push({amplitudes:a,ratio:fraction(V,W),purity:fraction(H.bound,norm)});
 for(const [n,l] of [[8,0],[16,0],[8,2],[16,2]]){
    const u=frame(n,l),T=state(u,u,a),T2=state(u,u,a.map(t=>t*t));
    const g=pauli(T),factor=T.scale**8n;
    const {lin,quad}=exterior(T,T2);
    assert(lin<=factor*H.lin);
    assert(quad<=lin+14n*prod(a)*factor);
    const upper=H.invariant*factor+96n*quad+72n*lin;
    assert(g<=upper&&upper<=H.bound*factor);
    if(!l){
       assert.equal(g,H.bound*factor);assert.equal(lin,H.lin*factor);assert.equal(quad,H.quad*factor);
       report.exactCB++;
    }
    if(g<H.bound*factor)report.strict++;
    report.paired++;
 }
 for(const [n,m] of [[8,16],[16,32]]){
    const u=frame(n,2),v=frame(m,2),T=state(u,v,a),g=pauli(T);
    assert(g<=H.bound*T.scale**8n);report.rectangular++;
    if(g<H.bound*T.scale**8n)report.strict++;
 }
 report.spectra++;
}
console.log(JSON.stringify({...report,details},null,2));
