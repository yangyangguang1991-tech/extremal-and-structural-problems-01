'use strict';
// Integer certificate. 8192 intervals in u. Every product and root in
// a nonnegative upper bound rounds up, except the inner root subtracted from 1.
const assert=require('node:assert/strict');
const M=10n**10n,N=8192n;
const up=(a,b)=>(a+b-1n)/b;
const top=(...a)=>up(a.reduce((p,x)=>p*x,1n),M**BigInt(a.length-1));
function lower(a,b,k){
 let lo=0n,hi=2n*M;
 assert(a>=0n&&b>0n&&hi**k*b>a);
 while(hi>lo+1n){let t=(lo+hi)/2n;if(t**k*b<=a)lo=t;else hi=t;}
 assert(lo**k*b<=a&&(lo+1n)**k*b>a);
 return lo;
}
const sqrt=x=>lower(x*M,1n,2n)+1n;
const min=(a,b)=>a<b?a:b;
const peaks=[0n,0n,0n,0n],at=[0,0,0,0];
const keep=(i,a,j)=>{if(a>peaks[i]){peaks[i]=a;at[i]=Number(j);}};
for(let i=0n;i<N;i++){
 const u=up((i+1n)*M,N);
 const h=min(lower(M*M,7n,2n),lower((N*N-i*i)*M*M,6n*N*N,2n))+1n;
 const inner=lower(100n*i*i*M**3n,1521n*N*N,3n);
 const x=lower((M-inner)**3n*M,1n,4n)+1n;
 const J=14n*top(x,x,x,x,h,h)+28n*top(x,x,h,u)
       +8n*top(x,u,sqrt(top(h,u)))+top(u,u);
 assert(1000n*J<5985n*M);
 keep(0,J,i);
 const z0=1458n*M/1000n,lim=14n*top(h,h)+top(z0,z0,J);
 assert(1000n*lim<13999n*M);
 keep(3,lim,i);
 const mixed=56n*top(h,sqrt(top(h,top(x,x,x,x,h)+top(x,x,u))))+8n*top(h,u);
 for(const [j,t] of [[1,0n],[2,M/5n]]){
  const w=top(5001n*M/5000n,t),z=1453n*M/1000n-29n*t/25n;
  const result=14n*top(M+6n*top(w,w),h,h)+top(w,z,mixed)+top(z,z,J);
  assert(12n*(5n*result+141n*top(t,t))+5n*M<840n*M);
  keep(j,result,i);
 }
}
console.log(JSON.stringify({variable:'u',pieces:Number(N),scale:String(M),
   maxima:peaks.map(String),intervalStarts:at,
   sharpCoefficientSquared:'243/16',roundedCoefficient:'39/10'},null,2));
