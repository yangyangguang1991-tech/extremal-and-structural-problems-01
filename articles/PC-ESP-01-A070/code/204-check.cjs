'use strict';
// Checks on Gaussian-integer frames. The continuum argument is in 204 and 205.
const assert=require('node:assert/strict');
const {cb,frame,pauli,state,exterior,report}=require('./186-frames.cjs');
const sum=xs=>xs.reduce((s,v)=>s+v,0n), parity=v=>{let k=0;while(v){k^=v&1;v>>=1;}return k};
const range=n=>Array.from({length:n},(_,i)=>i);
const gcd=(a,b)=>b?gcd(b,a%b):a;
const proofs={pairedGap:0,strictGap:0,skewStrings:0,oddCompressions:0,stabilizerStarts:0,pfaffians:0};
function diagonalTest(U,a){
 const n=U.n,d=BigInt(n),m=a.map(BigInt),sq=a.map(x=>x*x);
 const N=state(U,U,a),rho=state(U,U,sq),D=N.scale;
 const A=cb(a),meas=pauli(N),{lin,quad}=exterior(N,rho);
 const defect=A.invariant*D**8n+96n*quad+72n*lin-meas;
 const coeff=[];
 for(const shift of range(n))for(const sign of range(n)){
  const imag=parity(shift&sign),col=[];
  for(const k of range(8)){
   let r=0n,i=0n;
   for(const t of range(n)){
    const u=t^shift,s=parity(t&sign)?-1n:1n;
    const [x,y,z,w]=[U.re[u][k],U.im[u][k],U.re[t][k],U.im[t][k]].map(BigInt);
    r+=s*(x*z+y*w);i+=s*(x*w-y*z);
   }
   assert.equal(imag?r:i,0n);
   col.push(imag?i:r);
  }
  coeff.push({shift,sign,C:sum(col.map((v,i)=>v*BigInt(sq[i])))**2n,X:col[0]**2n});
 }
 const power=k=>sum(m.map(v=>v**k));
 assert.equal(sum(coeff.map(v=>v.X)),d*D**2n);
 assert.equal(sum(coeff.map(v=>v.C)),d*D**2n*power(4n));
 // Exterior() puts both terms on the D^8 scale. Raw rho coefficients use D.
 assert.equal(lin%D**4n,0n);
 const delta=d*((3n*power(4n)**2n-2n*power(8n))*D**4n+24n*(lin/D**4n))-sum(coeff.map(v=>v.C**2n));
 const gap=m[0]**2n-m[1]**2n;
 let anti=0n,mixed=0n;
 for(const p of coeff){
   let tr=0n,xx=0n;
   for(const q of coeff){
     const bit=parity((p.shift&q.sign)^(q.shift&p.sign));
     const s=bit?-1n:1n;tr+=s*q.C;xx+=s*q.X;
     if(bit)anti+=2n*p.C*q.C;
   }
   assert.equal(xx,d*p.X);
   assert(d*power(4n)*D**2n-tr>=d*gap**2n*(D**2n-p.X));
   mixed+=p.X*(d*power(4n)*D**2n-tr);
 }
 assert.equal(mixed,d*sum(coeff.map(p=>p.C*(D**2n-p.X))));
 const target=gap**4n*d*(d*D**4n-sum(coeff.map(p=>p.X**2n)));
 assert(d*defect>=delta*D**4n&&d*delta>=anti&&anti>=gap**2n*mixed&&gap**2n*mixed>=target&&target>=0n);
 assert(meas<=A.bound*D**8n);
 proofs.pairedGap++;if(target>0n)proofs.strictGap++;
 if(meas<A.bound*D**8n)report.strict++;
 else if(U.scale===1)report.exactCB++;
 report.paired++;
}
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
function odd(U){
 const n=U.n,D=BigInt(U.scale)**2n;
 let beta=0n,pair=0n;
 for(const shift of range(n))for(const sign of range(n))if(parity(shift&sign)){
   proofs.skewStrings++;
   function entry(i,j){
    let a=0n,b=0n;
    for(let t=0;t<n;t++){
     const u=t^shift,s=parity(t&sign)?-1n:1n;
     const [r,l]=mul([BigInt(U.re[u][i]),BigInt(U.im[u][i])],[BigInt(U.re[t][j]),BigInt(U.im[t][j])]);
     a+=s*r;b+=s*l;
    }
    return [a,b];
   }
   const xy=entry(0,1),p=xy[0]**2n+xy[1]**2n;
   pair+=p;
   let internal=0n,rows=0n;
   const v=range(7).map(i=>entry(0,i)),w=range(7).map(i=>entry(1,i));
   for(let i=2;i<7;i++){
     const norm=entry(i,0);assert.deepEqual(norm,v[i].map(q=>-q));
     rows+=(p+sum([...v[i],...w[i]].map(q=>q*q)))*D**2n;
     for(let j=i+1;j<7;j++){
      const l=mul(xy,entry(i,j)),m=mul(v[i],w[j]),r=mul(w[i],v[j]);
      internal+=sum(l.map((x,k)=>(x-m[k]+r[k])**2n));
      proofs.pfaffians++;
     }
   }
   // JJ* = |a|^2 I + vv* + ww*. Difference is the crossing norm.
   assert(rows-2n*internal>=p*D**2n);
   proofs.oddCompressions++;
   beta+=2n*internal;
 }
 const denom=3n*BigInt(n)*D**4n;
 assert.equal(2n*pair,BigInt(n)*D**2n);
 assert(3n*beta<=7n*denom);
 if(U.scale===1){assert.equal(beta,2n*denom);proofs.stabilizerStarts++;}
}
for(const n of [8,16,32])for(const l of [0,1,2,3])odd(frame(n,l));
const samples=[],spectra=[
 [9,6,3,3,3,3,3,1],[15,12,6,6,6,6,6,2],[20,12,4,4,4,4,4,1],
 [12,12,5,5,5,5,5,2],[33,24,10,10,10,10,10,7],[70,40,8,8,8,8,8,3],
 [25,16,8,8,8,8,8,5],[55,35,6,6,6,6,6,1],[75,21,8,8,8,8,8,1],
 [90,18,7,7,7,7,7,2],[57,44,9,9,9,9,9,7],[64,42,10,10,10,10,10,4]
];
for(const a of spectra){
 assert(4*a[1]>5*a[2]&&4*a[2]>5*a[7]&&(a[1]<8*a[2]||a[2]<8*a[7]));
 const B=cb(a).bound,den=sum(a.map(v=>BigInt(v)**2n))**4n,g=gcd(B,den);
 samples.push({amplitudes:a,purity:String(B/g)+'/'+String(den/g)});
 for(const n of [8,16])for(const l of [0,2])diagonalTest(frame(n,l),a);
 for(const [n,m] of [[8,16],[16,32]]){
   const S=state(frame(n,2),frame(m,2),a),p=pauli(S);
   assert(p<=B*S.scale**8n);
   if(p<B*S.scale**8n)report.strict++;
   report.rectangular++;
 }
 report.spectra++;
}
console.log(JSON.stringify({...proofs,...report,samples},null,2));
