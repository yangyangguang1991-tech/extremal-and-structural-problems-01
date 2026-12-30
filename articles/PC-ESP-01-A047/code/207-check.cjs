'use strict';
// Test exact purities of rectangular states, the paired reduction, and the losses.
// Gaussian integers with a common scale for each frame. No numerical eigensolver.
const assert=require('node:assert/strict');
const {sum,range,direct,walsh}=require('./206-check.cjs');
const parity=v=>{let k=0;while(v){k^=v&1;v>>=1;}return k;};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const stats={spectra:0,cb:0,protected:0,rotated:0,rectangular:0,terms:0,strict:0,lossTests:0};
let seed=20539;
const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>7)%n;};
function frame(n,r,mode){
 const R=range(n).map(i=>range(r).map(j=>i===j?1n:0n)),I=R.map(w=>w.map(()=>0n));
 let den=1n;
 function layer(a,b,c,keep){
  assert.equal(a*a+b*b,c*c);
  const p=range(n).slice(keep);
  for(let i=p.length-1;i>0;i--){const j=rand(i+1);[p[i],p[j]]=[p[j],p[i]];}
  function scale(i){for(let k=0;k<r;k++){R[i][k]*=c;I[i][k]*=c;}}
  if(keep){scale(0);scale(p.pop());}
  for(let j=0;j<p.length;j+=2){
   const x=p[j],y=p[j+1],imag=rand(2);
   for(let k=0;k<r;k++){
    const u=R[x][k],v=I[x][k],w=R[y][k],z=I[y][k];
    R[x][k]=a*u+b*(imag?-z:w); I[x][k]=a*v+b*(imag?w:z);
    R[y][k]=a*w+b*(imag?-v:-u);I[y][k]=a*z+b*(imag?u:-v);
   }
  }
  den*=c;
 }
 if(mode>0){layer(3n,4n,5n,1);layer(4n,3n,5n,1);}
 if(mode===2)layer(3999999n,4000n,4000001n,0);
 for(let i=0;i<r;i++)for(let j=0;j<r;j++){
  let u=0n,v=0n;
  for(let h=0;h<n;h++){
   u+=R[h][i]*R[h][j]+I[h][i]*I[h][j];v+=I[h][i]*R[h][j]-R[h][i]*I[h][j];
  }
  assert.equal(u,i===j?den*den:0n);assert.equal(v,0n);
 }
 return {n,R,I,den};
}
function matrix(U,V,mu){
 const R=[],I=[];
 for(let i=0;i<U.n;i++)for(let j=0;j<V.n;j++){
  let u=0n,v=0n;
  for(let k=0;k<mu.length;k++){
    u+=mu[k]*(U.R[i][k]*V.R[j][k]+U.I[i][k]*V.I[j][k]);
    v+=mu[k]*(U.I[i][k]*V.R[j][k]-U.R[i][k]*V.I[j][k]);
  }
  R.push(u);I.push(v);
 }
 return {R,I,n:U.n,m:V.n,den:U.den*V.den};
}
function measured({R,I}){
 const D=R.length;let p=0n;
 for(let h=0;h<D;h++){
  const a=[],b=[];
  for(let i=0;i<D;i++){
   const j=i^h;
   a.push(R[i]*R[j]+I[i]*I[j]);b.push(I[i]*R[j]-R[i]*I[j]);
  }
  walsh(a);walsh(b);
  for(let z=0;z<D;z++){
   const odd=parity(z&h);assert.equal(odd?a[z]:b[z],0n);
   p+=(odd?b[z]:a[z])**4n;
  }
 }
 stats.terms+=D*D;
 assert.equal(p%BigInt(D),0n);
 return p/BigInt(D);
}
function paired(U,mu,p0,mode){
 const S=matrix(U,U,mu),{R,I,n,den}=S,p=measured(S);
 const M=mu[0]*den,t=sum(mu.slice(1).map(x=>(x*den)**2n)),ideal=p0*den**8n;
 assert(p<=ideal);if(p<ideal)stats.strict++;
 if(!mode){assert.equal(p,ideal);stats.cb++;return p;}
 if(mode===1)stats.protected++;else stats.rotated++;
 const a=range(n).map(i=>R[(n+1)*i]),s=a[0],delta=M-s;
 assert(a.every(x=>x>=0n)&&delta>=0n&&delta*M**3n<=4n*t*t);
 let tr4=0n,Q=0n,L=0n;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   const k=n*i+j,g=R[k]*R[k]+I[k]*I[k];
   if(i!==j){Q+=g;L+=g*g;}
   if(!i||!j)continue;
   let u=0n,v=0n;
   for(let l=1;l<n;l++){
     u+=R[n*i+l]*R[n*j+l]+I[n*i+l]*I[n*j+l];
     v+=I[n*i+l]*R[n*j+l]-R[n*i+l]*I[n*j+l];
   }
   tr4+=u*u+v*v;
 }
 const D=tr4-sum(a.slice(1).map(x=>x**4n)),H=D+6n*delta**2n*M**2n;
 const diag=direct(a);
 assert(D>=0n&&3n*L<=H&&3n*Q*Q<=(3n*BigInt(mu.length)+2n)*H);
 assert(2n*(ideal-diag)>=11n*delta*M**7n+24n*D*M**4n);
 assert(625n*(p-diag)<=7434n*H*M**4n);
 assert(10n*(ideal-p)>=50n*delta*M**7n+D*M**4n);
 stats.lossTests++;return p;
}
const examples=[];
for(const input of [
 [60,7,6,5,4,3,2,2,1],[260,25,24,18,16,13,11,9,7,4,3,1],
 [10500,1250,900,640,335,220,159,22,1],
 [100,11,8,7,6,5,5,4],[45,5,5,4,2,2,1],[25,3,2,2,1]]){
 const mu=input.map(BigInt),r=mu.length,t=sum(mu.slice(1).map(x=>x*x));
 assert(25n*t<=mu[0]**2n&&10n*BigInt(r)*t*t<=mu[0]**4n);
 const n=2**Math.ceil(Math.log2(r)),m=2*n;
 const p0=direct(mu.concat(Array(n-r).fill(0n))),norm=(mu[0]**2n+t)**4n,k=gcd(p0,norm);
 paired(frame(n,r,0),mu,p0,0);
 const U=frame(n,r,2),V=frame(m,r,1);
 const p=paired(U,mu,p0,2),q=paired(V,mu,p0,1),joint=measured(matrix(U,V,mu));
 assert(joint**2n<=p*q);stats.rectangular++;stats.spectra++;
 examples.push({amplitudes:input,rank:r,purity:String(p0/k)+'/'+String(norm/k)});
}
// Check the constants at the outer parameter bounds, in rational form.
assert(6n*(26n**4n-25n**4n)<26n**4n);
assert(4n*19n*18n**2n*26n**4n>20n**4n*(26n**4n-25n**4n));
assert.equal(154n*225n+448n*8n*5n+14n*16n*64n,7434n*9n);
assert(12n*625n-7434n>=63n);
assert(3n*625n+20n<=30n*64n);
console.log(JSON.stringify({...stats,examples},null,2));
