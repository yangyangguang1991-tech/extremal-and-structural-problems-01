'use strict';
// Independent check of (2) and the sign of the Gauss sum using finite-field roots.
const assert=require('node:assert/strict');
function prime(n){for(let i=2;i*i<=n;i++)if(n%i===0)return false;return n>=2}
function pow(x,n,p){let a=1;while(n){if(n%2)a=a*x%p;x=x*x%p;n=Math.floor(n/2)}return a}
function gen(p){
 for(let x=2;x<p;x++){let y=x,c=1;while(y!==1){c++;y=y*x%p}if(c===p-1)return x}
}
let count=0,checks=0;
for(let p=3;p<=31;p++)if(prime(p)){
 let q=p*p,n=p-1,m=q*n,L=m+1;while(!prime(L))L+=m;
 assert.ok(L<5000000);const root=gen(L),g=gen(p);
 const z=pow(root,(L-1)/q,L),u=pow(z,p,L),t=pow(root,(L-1)/n,L);
 const inv=x=>pow((x+L)%L,L-2,L);
 const log=new Map();for(let j=0;j<n;j++)log.set(pow(g,j,p),j);
 const Q=a=>(pow(a,n,q)-1)/p;
 const R=[],F=[];
 for(let a=1;a<q;a++)if(a%p){
    const y=pow(z,a,L);
    R.push([a,log.get(a%p),Q(a),y,(y+1)*inv(y-1)%L]);
 }
 for(let w=1;w<p;w++){
   const a0=p-w;
   for(let a=1;a<p;a++)F[a]=pow(u,w*Q(a),L)*inv(pow(u,p-w*pow(a,p-2,p)%p,L)-1)%L;
   for(let j=1;j<n;j+=2){
     let T=0,tau=0,B=0,Y=0;
     for(const [a,d,r,y,f] of R){
       const chi=pow(t,j*d,L)*pow(u,p-w*r%p,L)%L;
       T=(T+chi*f)%L;tau=(tau+chi*y)%L;B=(B+a*inv(chi))%L;
     }
     B=B*inv(q)%L;
     for(let a=1;a<=n/2;a++)Y=(Y+2*F[a]*pow(t,n-j*log.get(a)%n,L))%L;
     const explicit=p*pow(t,j*log.get(a0),L)%L*pow(u,p-w*Q(a0)%p,L)%L*pow(z,a0,L)%L;
     assert.equal(tau,explicit);assert.equal(B,Y);assert.equal(T,2*tau*B%L);
     checks++;
   }
 }
 count++;
}
console.log(JSON.stringify({primes:count,characterChecks:checks}));