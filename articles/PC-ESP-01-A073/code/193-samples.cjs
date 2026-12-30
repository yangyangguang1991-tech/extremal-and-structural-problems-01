'use strict';
// Independent tensor calculations. Rational examples are represented by integer amplitudes.
const assert=require('node:assert/strict');
const {cb,frame,state,pauli,exterior,report}=require('./186-frames.cjs');
const prod=v=>v.reduce((a,b)=>a*b,1n);
const gcd=(a,b)=>b?gcd(b,a%b):a;
function fraction(a,b){const g=gcd(a,b);return (a/g)+'/'+(b/g);}
function J(x){return x**8n+14n*x**4n+1n;}
function verify(x,y,z){
 const a=[x*y*z,x*y,x*z,x,y*z,y,z,1n],t=a.slice();
 [t[3],t[4]]=[t[4],t[3]];
 const X=x*x,Y=y*y,Z=z*z;
 const delta=(Y*Z-X)*(X*Z-Y)*(X*Y-Z)*(X*Y*Z-1n);
 const ct=4n*(X*Y*Z)**2n+X*Y*Z*(X*X+1n)*(Y*Y+1n)*(Z*Z+1n)
         -((Y*Z*(X*X+1n))**2n+(X*Z*(Y*Y+1n))**2n+(X*Y*(Z*Z+1n))**2n);
 assert.equal(delta,ct);
 const v=prod([x,y,z].map(J));
 assert.equal(cb(a).bound,v);
 assert.equal(cb(t).bound-v,168n*delta);
}
// Both sides are polynomials of degree at most eight in each of x,y,z.
// Checking a 9 x 9 x 9 Cartesian grid proves their coefficient equality.
for(let x=1n;x<=9n;x++)for(let y=1n;y<=9n;y++)for(let z=1n;z<=9n;z++)verify(x,y,z);
const examples=[
 [1,1,1],[2,2,2],[3,3,3],[4,4,4],[8,8,8],
 [3,3,2],[6,6,2],[5,5,1],[9,8,2],[5,4,3],[7,5,2],
 [4,2,2],[6,3,2],[7,3,2],[8,4,2],[16,4,2],[20,5,2],
 [81,9,3],[12,7,4],[10,8,4],[8,5,1]
];
const details=[];
for(const t of examples){
 const [x,y,z]=t;
 assert(x>=y&&y>=z&&z>=1);
 const raw=[x*y*z,x*y,x*z,x,y*z,y,z,1],a=raw.slice().sort((m,n)=>n-m);
 const j=prod(t.map(r=>J(BigInt(r))));
 const norm=prod(t.map(r=>BigInt(1+r*r)**4n)),ideal=cb(a);
 const u=frame(8,0);
 assert.equal(pauli(state(u,u,raw)),j);
 assert((ideal.bound>j)===(x<y*z));
 if(x===z){
    const b=BigInt(x)**2n,c=(b+1n)**2n;
    assert.equal(ideal.bound-j,168n*b**3n*(c-b)*(c-4n*b)**2n);
 }
 for(const [n,l] of [[8,0],[16,0],[8,1],[16,1]]){
   const q=frame(n,l),s=state(q,q,a),v=pauli(s),f=s.scale**8n;
   const {lin,quad}=exterior(s,state(q,q,a.map(x=>x*x)));
   const bound=ideal.invariant*f+96n*quad+72n*lin;
   assert(v<=bound&&bound<=f*ideal.bound);
   if(!l){assert.equal(v,f*ideal.bound);report.exactCB++;}
   if(v<f*ideal.bound)report.strict++;
   report.paired++;
 }
 for(const [n,m] of [[8,16],[16,32]]){
   const q=state(frame(n,1),frame(m,1),a),v=pauli(q);
   assert(v<=ideal.bound*q.scale**8n);
   if(v<ideal.bound*q.scale**8n)report.strict++;
   report.rectangular++;
 }
 details.push({ratios:t,product:fraction(j,norm),sorted:fraction(ideal.bound,norm),region:x>=y*z*z&&y>=z*z?'A':x*x<=y*y*z?'B':x>=y*z?'L':'R'});
 report.spectra++;
}
console.log(JSON.stringify({...report,polynomialGrid:729,unsorted:examples.length,details},null,2));
