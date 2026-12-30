"use strict";
// 157H. Interval conventions and gamma evaluation from 157A. All interval endpoints are integers in units of 1e-36.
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
// Return a strict enclosure for x_{k/2}(a), a in units of 1e-36.
function quantile(k,a){
  let lo=0n,hi=4n*k*N;
  check(0n<a&&a<N&&score(k,[hi,hi]).a[1]<a,"quantile range");
  for(let j=0;j<76;j++){
    const m=(lo+hi)/2n,v=score(k,[m,m]).a;
    if(v[0]>a)lo=m;
    else if(v[1]<a)hi=m;
    else break;
  }
  return [lo,hi];
}
function diff(k,a){
  return sub(score(k,quantile(k,a)).T,score(k+1n,quantile(k+1n,a)).T);
}
function data(k,lo,hi){
  const x=[quantile(k,hi)[0],quantile(k,lo)[1]],w=score(k,x);
  const c=sub(x,w.p),u=sub(one,c);
  check(c[0]>0n&&u[0]>0n,"offset");
  return {T:w.T,v:div(c,sqrt(w.p)),R:div(mul(u,u),scale(add(w.p,one),2n))};
}
function decimal(a){
  const d=10n**26n;
  const L=a[0]/d,H=ceil(a[1],d);
  check(a[0]>0n&&H<10n**10n&&H-L<=2n,"width");
  return [L,H].map(x=>"0."+x.toString().padStart(10,"0")).join(" ");
}
const lower=[17498466n,23227445n,26707109n,29113082n,30903445n,32302113n,33433488n,34372942n,35169139n,35855079n];
for(let k=1n;k<=10n;k++){
 const u=lower[Number(k-1n)],unit=N/100000000n;
 let lo=u*unit,hi=lo+unit;
 check(diff(k,lo)[0]>0n&&diff(k,hi)[1]<0n,"initial sign");
 for(let j=0;j<30;j++){
   const m=(lo+hi)/2n, w=diff(k,m);
   if(w[0]>0n)lo=m;
   else if(w[1]<0n)hi=m;
   else break;
 }
 check(diff(k,lo)[0]>0n&&diff(k,hi)[1]<0n,"final sign");
 const a=data(k,lo,hi),b=data(k+1n,lo,hi);
 const dv=sub(b.v,a.v), dR=sub(a.R,b.R);
 check(dv[0]>0n&&dR[0]>0n,"speed signs");
 const d=div(mul(a.T,dR),scale(dv,2n));
 console.log(String(k),decimal([lo,hi]),decimal(d));
}
console.log("157H PASS");