"use strict";
// Rational interval subdivision for 155G. Endpoints are exact multiples of 1/N.
// No floating point decisions and no external packages.
const N=1n<<24n;
const floor=(a,b)=>a/b, ceil=(a,b)=>(a+b-1n)/b;
function sqrtFloor(a){
  let lo=0n,hi=N;
  while(hi-lo>1n){
    const x=(hi+lo)/2n;
    if(x*x<=a)lo=x;else hi=x;
  }
  return lo;
}
function certify(d,cNum){
  const c=ceil(BigInt(cNum)*N,100n),lambda=ceil(N,2n*BigInt(d));
  let leaves=0,depth=0;
  function box(a,b,u,v,j){
    if(a+u>N){leaves++;return;}
    const x=6n*a-3n*N+2n*u,y=6n*b-3n*N+2n*v;
    const r=x>0n?x:y<0n?-y:0n;
    const h=2n*N+floor(2n*r*r+4n*u*u,9n*N);
    if(h>2n*c){leaves++;return;}
    if(a>0n&&b<N){
      const pq=a*(N-a)<b*(N-b)?a*(N-a):b*(N-b);
      const M=N+ceil(v*N,a);
      const B=ceil(82n*v*N,100n*sqrtFloor(pq))+ceil(lambda*v,N-b);
      const C=ceil(M*(N+2n*lambda),N)+ceil(2n*B,3n);
      const lower=h-ceil(lambda*N*N,pq)-ceil((C-N)*(2n*c-h),N);
      if(lower>c){leaves++;return;}
    }
    if(j>=24)throw Error("Did not close at "+[a,b,u,v].join(","));
    depth=Math.max(depth,j+1);
    const m=(a+b)/2n,t=(u+v)/2n;
    box(a,m,u,t,j+1);box(a,m,t,v,j+1);
    box(m,b,u,t,j+1);box(m,b,t,v,j+1);
  }
  box(0n,N,0n,N,0);
  console.log("D >="+d,"coefficient "+cNum+"/400","leaves",leaves,"max depth",depth);
}
for(const row of [[3,108],[4,112],[5,114],[6,116],[8,117],[10,118]])certify(...row);
console.log("155G PASS all rectangles, including boundaries.");
