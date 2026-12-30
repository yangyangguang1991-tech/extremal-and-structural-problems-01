'use strict';
const assert=require('node:assert/strict'),{frame,state,exterior}=require('./186-frames.cjs');
const seq=n=>Array.from({length:n},(_,i)=>i);
const parity=a=>{let k=0;for(;a;a&=a-1)k^=1;return k;};
const gcd=(a,b)=>b?gcd(b,a%b):a;
function fraction(x,y){const h=gcd(x,y);return x/h+'/'+(y/h);}
const sq=([x,y])=>x*x+y*y;
const mult=([x,y],[u,v])=>[x*u-y*v,x*v+y*u];
const sum=a=>a.reduce((x,y)=>x+y,0n);
const values=[];let labels=0,pfaffians=0,skew=0;
function pf(B,i,j,k,l){
 const a=mult(B[i][j],B[k][l]),b=mult(B[i][k],B[j][l]),c=mult(B[i][l],B[j][k]);
 return [a[0]-b[0]+c[0],a[1]-b[1]+c[1]];
}
function tilted(r,k){
 const n=2*r,u=frame(n,0),a=k*k-1,b=2*k;
 u.scale=k*k+1;
 for(let i=0;i<n;i++)for(let j=0;j<8;j++)u.re[i][j]=i===j&&j<r?a:i===j+r&&j<r?b:0;
 return u;
}
function check(u,r,tilt=0){
 const d=u.n,R=BigInt(r),D=BigInt(d),U=BigInt(u.scale),scale=U**8n;
 const t=state(u,u,seq(8).map(i=>+(i<r)));
 const {lin}=exterior(t,t);
 assert.equal(lin%scale,0n);
 // lin is multiplied by the eighth power of state.scale, and state.scale = U^2.
 const weight=lin/scale;
 let S=0n,H=0n,swap=0n,A=0n,F=0n,K=0n;
 for(let x=0;x<d;x++)for(let z=0;z<d;z++){
   const sign=parity(x&z)?-1n:1n;
   // Ignore the common Pauli phase. Only squared magnitudes are used.
   function form(conj){
     return seq(r).map(i=>seq(r).map(j=>{
       let p=0,q=0;
       for(let y=0;y<d;y++){
         const f=parity(y&z)?-1:1,w=y^x;
         const a=u.re[w][i]*f,b=(conj?-1:1)*u.im[w][i]*f,c=u.re[y][j],e=u.im[y][j];
         p+=a*c-b*e;q+=a*e+b*c;
       }
       assert(Number.isSafeInteger(p)&&Number.isSafeInteger(q));
       return [BigInt(p),BigInt(q)];
     }));
   }
   const M=form(true),B=form(false),b=sum(B.flat().map(sq)),m=sum(M.flat().map(sq));
   const s=sq([0,1].map(k=>sum(seq(r).map(i=>M[i][i][k]))));
   assert(s<=R*m);
   S+=s*s;H+=b*b;swap+=sign*b*b;A+=s*m;K+=s;labels++;
   if(sign<0n){
     skew++;
     for(let i=0;i<r;i++)for(let j=0;j<r;j++)assert(B[i][j][0]+B[j][i][0]===0n&&B[i][j][1]+B[j][i][1]===0n);
     let p=0n;
     for(let i=0;i<r;i++)for(let j=i+1;j<r;j++)for(let k=j+1;k<r;k++)for(let l=k+1;l<r;l++){
       p+=sq(pf(B,i,j,k,l));pfaffians++;
     }
     assert(8n*R*p<=(R-2n)*b*b);F+=p;
   }
 }
 assert.equal(K,D*R*U**4n);
 assert.equal(S,H);assert.equal(swap,A);
 assert.equal(3n*D*weight,2n*F);
 const bin=R*(R-1n)*(R-2n)/6n;
 assert(4n*weight*D*R**3n<=S*bin);
 assert(S<=scale*D*R**3n);
 const item={rank:r,dimension:d,frame:tilt?'tilt '+tilt:u.scale===1?'coordinate':'complex',
   overlap:fraction(4n*weight,bin*scale),pauli:fraction(S,scale*D*R**3n)};
 if(tilt){
   const y=BigInt(2*tilt)**2n,den=U**2n,missing=scale*D*R**3n-S;
   assert.equal(4n*weight*D*R**3n,S*bin);
   assert.equal(missing,4n*y*(den-y)*(den-2n*y)**2n*D*R**3n);
   assert(16n*missing<scale*D*R**3n);
   item.distance=fraction(y,den);
 }
 values.push(item);
}
for(const n of [8,16])for(const r of [3,4,5,6,7,8])for(const k of [0,2])check(frame(n,k),r);
for(const r of [4,8])for(const k of [16,20,32])check(tilted(r,k),r,k);
console.log(JSON.stringify({tests:values.length,labels,skew,pfaffians,values},null,2));
