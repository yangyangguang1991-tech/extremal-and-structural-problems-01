'use strict';
// Flag construction. Real and imaginary parts are exact scaled integers.
const assert=require('node:assert/strict');
const {sum,range,walsh,direct}=require('./206-check.cjs');
let terms=0;
function purity(amp){
 const n=amp.length;
 let total=0n;
 for(let h=0;h<n;h++){
  const a=[],b=[];
  for(let i=0;i<n;i++){
   const [x,y]=amp[i],[u,v]=amp[i^h];
   a.push(x*u+y*v);b.push(x*v-y*u);
  }
  walsh(a);walsh(b);
  for(let i=0;i<n;i++){
   assert(a[i]===0n||b[i]===0n);
   total+=a[i]**4n+b[i]**4n;
  }
  terms+=n;
 }
 assert.equal(total%BigInt(n),0n);return total/BigInt(n);
}
function sums(a){
 const n=a.length;
 let T=0n,S=0n;
 for(let i=1;i<n;i++)for(let j=1;j<n;j++)if(i!==j){
   const p=a[i]*a[j]*a[i^j];T+=p*p;
   for(let k=1;k<n;k++)S+=p*a[k]*a[i^k]*a[j^k]*a[i^j^k];
 }
 return {T,S};
}
const rows=[];
for(const [x,y] of [[5n,0n],[3n,4n]]){
 // A=(x+iy)*[[9,4],[12,-3]] has singular values 75 and 25.
 const A=[9n,4n,12n,-3n].map(q=>[q*x,q*y]);
 assert.equal(x*x+y*y,25n);assert.equal(9*4-12*3,0);
 assert.equal(25*(9*9+12*12),75**2);assert.equal(25*(4*4+3*3),25**2);
 const base=purity(A),M=75n,L=[M,25n],P=direct(L);
 const S4=sum(L.map(z=>z**4n)),H=100n;
 const entry4=sum(A.map(([u,v])=>(u*u+v*v)**2n));
 const real4=sum(A.map(([u,v])=>u**4n+v**4n-6n*u*u*v*v));
 const C=12n*entry4+2n*real4;
 assert(C>=0n&&C<=14n*S4);
 for(const r of [1,2,4,8]){
  const R=BigInt(r),d=4*r,amp=range(d*d).map(()=>[0n,0n]);amp[0]=[H,0n];
  for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let k=0;k<r;k++)
    amp[((2+i)*r+k)*d+(2+j)*r+k]=A[i*2+j];
  const measured=purity(amp);
  assert.equal(measured,H**8n+H**4n*R*C+R**4n*base);
  const b=range(d).map(i=>i>0&&i<=2*r?L[Math.floor((i-1)/r)]:0n);
  const norm2=sum(b.map(z=>z*z)),{T,S}=sums(b);
  assert(T<=M*M*norm2**2n&&S*S<=M*M*norm2**6n);
  const sorted=direct(b.with(0,H)),shifted=direct(b);
  assert.equal(sorted,H**8n+14n*H**4n*R*S4+28n*H*H*T+8n*H*S+shifted);
  assert(shifted<=R**4n*P&&R**4n*P-shifted<=16n*M*M*norm2**3n);
  const gap=measured-sorted,main=R**4n*(base-P)-H**4n*R*(14n*S4-C);
  assert.equal(gap-main,R**4n*P-shifted-28n*H*H*T-8n*H*S);
  rows.push({phase:[Number(x),Number(y)],copies:r,rank:2*r+1,coefficient:String(C),
    chi:String(14n*S4-C),flagged:String(measured),ordered:String(sorted)});
 }
}
console.log(JSON.stringify({terms,checks:rows.length,rows},null,2));
