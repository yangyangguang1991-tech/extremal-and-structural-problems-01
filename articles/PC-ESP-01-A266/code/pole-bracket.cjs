'use strict';
// Rigorous enclosures of the one-pole variational thresholds.
// Fixed decimal inputs are only proposed evaluation points.
// The polynomial enclosure refines the earlier 152D calculation.
const check=(ok,s)=>{if(!ok)throw Error(s)};
const S=10n**32n,C=10n**13n,output=10n**9n;
const M=128, step=BigInt(M*2), H=step**2n;
const abs=x=>x<0n?-x:x;
const product=(a,b)=>{
  const c=Array(a.length+b.length-1).fill(0n);
  for(let j=0;j<a.length;j++)for(let k=0;k<b.length;k++)c[j+k]+=a[j]*b[k];
  return c;
};
const power=(a,k)=>{
  if(k===0)return [1n];
  const b=power(a,k>>1),sq=product(b,b);
  return (k&1)?product(sq,a):sq;
};
function combine(a,b,u=1n,v=1n){
  return Array.from({length:Math.max(a.length,b.length)},(_,i)=>u*(a[i]||0n)+v*(b[i]||0n));
}
function norm(a){return a.reduce((r,x)=>r+abs(x),0n)}
// On [-1,1] integrate the quotient polynomial and bound the pointwise residual.
const avg=45045n; // lcm of 1,3,5,7,9,11,13
function integrate(P,Q,numer){
  const denom=2n*Q[0]-norm(Q);
  check(denom>0n,'denominator');
  const rem=P.map(x=>S*numer*x);
  let middle=0n;
  for(let j=0;j<=13;j++){
    const v=rem[j]/Q[0];
    if(j%2===0)middle+=v*(avg/BigInt(j+1));
    for(let k=0;k<Q.length;k++)rem[j+k]=(rem[j+k]||0n)-v*Q[k];
  }
  return [middle,(avg*norm(rem)+denom-1n)/denom];
}
function area(n){
  // 3.14159265358979323846264338327950 < pi < ...951.
  const p=314159265358979323846264338327950n;
  let l=n%2?S*S/(p+1n):S/2n, h=n%2?S*S/p+1n:S/2n;
  for(let k=(n%2?3:4);k<=n;k+=2){
    l=l*BigInt(k-1)/BigInt(k-2);h=h*BigInt(k-1)/BigInt(k-2)+1n;
  }
  return [l,h];
}
function pi(){
  const T=S*10000n;
  function atan(x){
    let y=0n;
    for(let k=0n;k<32n;k++){
      const j=2n*k+1n;
      y+=(k%2n?-1n:1n)*(T/(j*x**j));
    }
    check(65n*x**65n>T,'remainder');
    return y;
  }
  const m=16n*atan(5n)-4n*atan(239n), p=314159265358979323846264338327950n*10000n;
  check(p<m-660n&&m+660n<p+10000n,'pi');
}
pi();
function enclose(n,c){
  let ma=0n,da=0n,mb=0n,db=0n;
  for(let i=0;i<M;i++){
    const a=BigInt(2*i+1);
    const z=[2n*a*step,2n*step], u=[H+a*a,2n*a,1n], d=[H-a*a,-2n*a,-1n];
    const w=power(z,2).map(x=>BigInt(n-2)*x),s=power(d,2),t=power(d,n-1);
    const k=combine(t,product(power(u,n-3),combine(w,s,1n,-1n)),c,C);
    const numerator=product(product(power(z,n-1),power(u,n*(n-3)-1)),combine(w,s));
    const denominator=power(k,n-1);
    const v=H*C**BigInt(n-1);
    const [j,jerr]=integrate(numerator,denominator,v);
    const [l,lerr]=integrate(product(numerator,t),product(denominator,k),v*C);
    ma+=l;da+=lerr;mb+=j;db+=jerr;
  }
  const [l,u]=area(n),p=BigInt(n-1),k=2n*p**BigInt(n),Q=S*S*avg*BigInt(M);
  const B0=(ma-da)*k*l,B1=(ma+da)*k*u,D0=(mb-db)*k*l,D1=(mb+db)*k*u;
  check(B0>0n&&D0>0n&&c>C,'positive integrals');
  const Y=2n**p;
  // Concavity gives a tangent upper bound for P. Its slope is always above 1.
  const lb=C*(p*Y*Q-D1)*output/(p*Q*c);
  const excess=C*(p*Y*Q-D0)-p*c*B0;
  const ub=((p*C*B1+(excess>0n?excess:0n))*output)/(p*C*Q)+1n;
  console.log(n,c.toString(),lb.toString(),ub.toString());
  check(lb>output&&ub>lb&&ub-lb<=2n,'threshold width');
}
const rows=[28907903555545n,36271655034597n,42170553513463n,47850740472355n,54182056049627n,61621522904272n,70443103705530n,80870395954606n,93133721742791n];
console.log('n  c times 10^13  lower and upper limits times 10^9');
rows.forEach((c,j)=>enclose(j+4,c));
