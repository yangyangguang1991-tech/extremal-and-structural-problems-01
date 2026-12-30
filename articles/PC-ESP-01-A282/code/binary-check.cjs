"use strict";
// Rational interval subdivision for 155G. Endpoints are exact multiples of 1/N.
// No floating point decisions and no external packages.
const N=1n<<30n;
const floor=(a,b)=>a/b, ceil=(a,b)=>(a+b-1n)/b;
function sqrtFloor(a){
  let lo=0n,hi=N;
  while(hi-lo>1n){
    const x=(hi+lo)/2n;
    if(x*x<=a)lo=x;else hi=x;
  }
  return lo;
}
// Compressed spectral row bounds. For k>=3 use the decreasing CR summands.
for(let d=2n;d<=8n;d++){
  let total=d<8n?ceil(N*d,4n*(d+1n)):N/4n;
  let mult=1n;
  for(let k=1n;k<=32n;k++){
    mult=mult*(k+d-1n)/k;
    if(k>=3n)total+=ceil(N*d*d,2n*k*k*mult);
  }
  total+=ceil(N,1024n);
  if(total*2500n>=729n*N)throw Error("row bound");
  console.log("CR row group",String(d),"squared upper numerator",String(total));
}
function certify(d,cNum){
  const c=ceil(BigInt(cNum)*N,250n),lambda=ceil(N,2n*BigInt(d));
  let leaves=0,depth=0;
  function box(a,b,u,v,j){
    if(a+u>N){leaves++;return;}
    const x=6n*a-3n*N+2n*u,y=6n*b-3n*N+2n*v;
    const r=x>0n?x:y<0n?-y:0n;
    const den=9n*N*N-r*r-2n*u*u;
    if(den<=0n){leaves++;return;}
    const h=floor(18n*N*N*N,den);
    if(h>2n*c){leaves++;return;}
    if(a>0n&&b<N){
      const pq=a*(N-a)<b*(N-b)?a*(N-a):b*(N-b);
      const M=N+ceil(v*N,a);
      const B=ceil(54n*v*N,100n*sqrtFloor(pq))+ceil(lambda*v,N-b);
      const C=ceil(M*(N+2n*lambda),N)+ceil(2n*B,3n);
      const lower=h-ceil(lambda*N*N,pq)-ceil((C-N)*(2n*c-h),N);
      if(lower>c){leaves++;return;}
    }
    if(j>=30)throw Error("Did not close at "+[a,b,u,v].join(","));
    depth=Math.max(depth,j+1);
    const m=(a+b)/2n,t=(u+v)/2n;
    box(a,m,u,t,j+1);box(a,m,t,v,j+1);
    box(m,b,u,t,j+1);box(m,b,t,v,j+1);
  }
  box(0n,N,0n,N,0);
  console.log("D >="+d,"coefficient "+cNum+"/1000","leaves",leaves,"max depth",depth);
}
for(const row of [[3,273],[4,283],[5,289],[6,293],[8,298],[10,301],[15,305],[20,308],[30,310],[80,313]])certify(...row);
console.log("PASS");
