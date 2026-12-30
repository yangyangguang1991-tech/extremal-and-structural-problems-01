"use strict";
// 157A. All interval endpoints are integers in units of 1e-36.
// Floating point is never used for a decision on a noninteger quantity.
const N=10n**36n;
const ceil=(a,b)=>(a+b-1n)/b;
const check=(z,m)=>{if(!z)throw Error(m);};
const integer=n=>[BigInt(n)*N,BigInt(n)*N];
const frac=(a,b)=>[BigInt(a)*N/BigInt(b),ceil(BigInt(a)*N,BigInt(b))];
const add=([a,b],[c,d])=>[a+c,b+d],sub=([a,b],[c,d])=>[a-d,b-c];
const neg=([a,b])=>[-b,-a];
function mul([a,b],[c,d]){
  if(a>=0n&&c>=0n)return [a*c/N,ceil(b*d,N)];
  const z=[a*c,a*d,b*c,b*d];
  const L=z.reduce((x,y)=>x<y?x:y),H=z.reduce((x,y)=>x>y?x:y);
  return [L<0n?-ceil(-L,N):L/N,H<0n?-((-H)/N):ceil(H,N)];
}
function div([a,b],[c,d]){
  check(a>=0n&&c>0n,"division signs");
  return [a*N/d,ceil(b*N,c)];
}
function scale([a,b],p,q=1n){
  check(a>=0n&&p>=0n&&q>0n,"scale signs");
  return [a*p/q,ceil(b*p,q)];
}
function sqrtInt(x){
  let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));
  for(;;){const b=(a+x/a)/2n;if(b>=a)return a;a=b;}
}
function sqrt([a,b]){
  check(a>=0n,"negative root");
  const u=sqrtInt(a*N),v=sqrtInt(b*N);
  check(u*u<=a*N&&(v+1n)**2n>b*N,"sqrt verification");
  return [u,v+1n];
}
const one=integer(1);
function atanInv(q){
  let s=integer(0),pow=q;
  for(let j=0n;j<=40n;j++){
    let w=frac(1n,pow*(2n*j+1n));
    s=(j%2n===0n?add:sub)(s,w);
    pow*=q*q;
  }
  return [s[0]-ceil(N,83n*pow),s[1]];
}
const pi=sub(scale(atanInv(5n),16n),scale(atanInv(239n),4n));
function expNeg(x){
  // Use the positive series for exp(x), 0 <= x <= 4.
  check(x[0]>=0n&&x[1]<=4n*N,"exponential domain");
  let w=one,s=one;
  for(let j=1n;j<=60n;j++){
    w=scale(mul(w,x),1n,j);
    s=add(s,w);
  }
  // Ratio of all later terms < 1/2.
  return div(one,[s[0],s[1]+w[1]]);
}
function score(k,x){
  // p=k/2. Compute H = exp(-x) x^p/Gamma(p+1).
  const p=frac(k,2n),r=expNeg(scale(x,1n,k)),r2=mul(r,r);
  let h=(k%2n===0n)?one:mul(r,sqrt(div(scale(x,4n),pi)));
  const w=mul(r2,x);
  for(let j=k%2n+2n;j<=k;j+=2n)h=mul(h,scale(w,2n,j));
  // Lower regularized Gamma = H times a positive series.
  let v=one,s=one;
  for(let j=1n;;j++){
    check(j<3000n,"series length");
    v=scale(mul(v,x),2n,k+2n*j);
    s=add(s,v);
    if(v[1]<1000000n&&4n*x[1]<(k+2n*j+2n)*N){
      s=[s[0],s[1]+v[1]];break;
    }
  }
  return {a:sub(one,mul(h,s)),T:mul(sqrt(p),h),p,x};
}
function tangent(k,a,x){
  const v=score(k,x);
  return add(v.T,mul(sub(a,v.a),mul(sub(x,v.p),div(one,sqrt(v.p)))));
}
function step(k,dir){
  const x=frac(k+1n,2n),delta=frac(5n,12n*k);
  return dir===1n?add(add(x,frac(1,2)),delta):sub(sub(x,frac(1,2)),delta);
}
const K=1100n,last=320n;
let prev=integer(0),atLast,minGap=N,comparisons=0;
for(let k=1n;k<=K;k++){
  const f=score(k,frac(k+1n,2n));
  check(prev[1]<f.a[0]&&f.a[1]<N/2n,"ordered masses "+k);
  prev=f.a;
  if(k===last)atLast=f.a;
  for(const dir of [-1n,1n]){
    if(k+dir<1n||k+dir>K)continue;
    const gap=f.T[0]-tangent(k+dir,f.a,step(k,dir))[1];
    check(gap>0n,"unproved comparison "+k+" "+dir);
    comparisons++;
    if(gap<minGap)minGap=gap;
  }
}
const delta=N/2n-atLast[1];
check(4n*pi[0]*delta*delta*K>9n*N*N*N,"tail ranks");
console.log("157A comparisons",comparisons,"positive gap units 1e-36",String(minGap));
console.log("mass rank 320 in 1e-36",atLast.map(String).join(", "));
// Rational threshold brackets. All masses below use denominator 1e8.
function certifiedScore(k,units){
  let lo=0n,hi=4n*k*N;
  const a=units*(N/100000000n);
  check(score(k,[hi,hi]).a[1]<a,"root right");
  for(let j=0;j<65;j++){
    const mid=(lo+hi)/2n;
    const v=score(k,[mid,mid]).a;
    if(v[0]>a)lo=mid;
    else if(v[1]<a)hi=mid;
    else throw Error("not separated");
  }
  return score(k,[lo,hi]).T;
}
const lower=[17498466n,23227445n,26707109n,29113082n,30903445n,32302113n,33433488n,34372942n,35169139n,35855079n];
for(let i=0;i<lower.length;i++){
  const k=BigInt(i+1),u=lower[i];
  check(certifiedScore(k,u)[0]>certifiedScore(k+1n,u)[1],"left threshold");
  check(certifiedScore(k,u+1n)[1]<certifiedScore(k+1n,u+1n)[0],"right threshold");
  console.log("transition",String(k),"strictly between",String(u),String(u+1n),"in 1e-8");
}
console.log("157A PASS");
