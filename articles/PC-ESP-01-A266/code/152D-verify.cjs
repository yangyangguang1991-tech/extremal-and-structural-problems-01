"use strict";
// node ./152D-verify.cjs
// All bounds in the proof use BigInt. The intervals include both end points.
const S=10n**22n;
function abs(x){return x<0n?-x:x;}
function add(a,b) {
  return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n));
}
function mul(a,b) {
  let r=Array(a.length+b.length-1).fill(0n);
  for(let i=0;i<a.length;i++) for(let j=0;j<b.length;j++) r[i+j]+=a[i]*b[j];
  return r;
}
const times=(a,k)=>a.map(t=>k*t);
function pow(a,n) {
  if(n===0)return [1n];
  if(n===1)return a;
  const r=pow(a,Math.floor(n/2)),q=mul(r,r);
  return n%2?mul(q,a):q;
}
function check(b,message) {if(!b)throw Error(message);}
function absSum(a) {return a.reduce((s,x)=>s+abs(x),0n);}
// Enclose the mean of P/Q times 105*S on [-1,1].
// R is the degree-seven approximation to S*P/Q. The residual is exact.
function enclose(P,Q) {
  const low=Q[0]-absSum(Q.slice(1));
  check(low>0n,"Denominator needs smaller interval");
  const residual=times(P,S);
  let integral=0n;
  for(let i=0;i<=7;i++) {
    const k=(residual[i]??0n)/Q[0];
    if(i%2===0) integral+=k*(105n/BigInt(i+1));
    for(let j=0;j<Q.length;j++) residual[i+j]=(residual[i+j]??0n)-k*Q[j];
  }
  const err=(105n*absSum(residual)+low-1n)/low;
  return [integral-err,integral+err];
}
function atanInterval(d) {
  let l=0n,u=0n;
  for(let j=0n;j<20n;j++){
    let k=S/((2n*j+1n)*d**(2n*j+1n));
    if(j%2n===0n) {l+=k;u+=k+1n;} else {l-=k+1n;u-=k;}
  }
  return [l,u+S/(41n*d**41n)+1n];
}
const [a,b]=atanInterval(5n),[c,d]=atanInterval(239n);
const piL=16n*a-4n*d,piU=16n*b-4n*c;
function areaInterval(n) {
  let l=n%2?S*S/piU:S/2n, u=n%2?S*S/piL+1n:S/2n;
  for(let i=n%2?3n:4n;i<=BigInt(n);i+=2n) {
    l=l*(i-1n)/(i-2n);
    u=u*(i-1n)/(i-2n)+1n;
  }
  return [l,u];
}
const scale=10000000n;
function compute(n,C,R,N=128) {
  const m=BigInt(n),H=2n*BigInt(N),L=H*H;
  let bl=0n,bu=0n,dl=0n,du=0n;
  for(let j=0;j<N;j++) {
    const t=[BigInt(2*j+1),1n],t2=mul(t,t);
    const d=add([L],times(t2,-1n)),u=add([L],t2),z=times(t,2n*H);
    const d2=mul(d,d),w=times(mul(z,z),m-2n),v=add(d2,w);
    const dp=pow(d,n-1);
    const K=add(times(dp,C),times(mul(pow(u,n-3),add(w,times(d2,-1n))),scale));
    const P=times(mul(mul(pow(z,n-1),pow(u,n*(n-3)-1)),v),L*scale**(m-1n));
    const Q=pow(K,n-1);
    const [l,h]=enclose(P,Q);
    const [x,y]=enclose(times(mul(P,dp),scale),mul(Q,K));
    bl+=x;bu+=y;dl+=l;du+=h;
  }
  check(bl>0n&&dl>0n,"Increase partition");
  const [cl,cu]=areaInterval(n),den=S*S*105n*BigInt(N),num=2n*(m-1n)**m;
  bl*=num*cl;bu*=num*cu;dl*=num*cl;du*=num*cu;
  // decimal digits below are for display only
  const fmt=x=>String(x*10n**10n/den);
  console.log("n",n,"c*1e7",String(C),"R*1e7",String(R),
    "B,D endpoints scaled by 1e10 then floored",...[bl,bu,dl,du].map(fmt));
  check(bu*scale<R*den,"B upper");
  check((R*den+(C-scale)*bl)*(m-1n)*scale+dl*scale**2n>2n**(m-1n)*scale**2n*den*(m-1n),"flux lower");
}
const rows=[
 [4,28907904n,11863900n],
 [5,36271656n,18573700n],
 [6,42170554n,33568400n],
 [7,47850741n,63502600n],
 [8,54182057n,120141700n],
 [9,61621523n,223985200n],
 [10,70443104n,410735200n],
];
for(const row of rows)compute(...row);
console.log("152D PASS",rows.length,"dimensions checked");
