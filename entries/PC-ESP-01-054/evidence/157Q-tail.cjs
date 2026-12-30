"use strict";
// 157Q. Based on 157A. All interval endpoints are integers in units of 1e-36.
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
check(score(1n,frac(9,10)).a[0]>frac(7,40)[1],"x lower bound");
const c4=scale(expNeg(integer(4)),128n,6n);
check(mul(c4,sqrt(scale(pi,2n)))[0]>frac(39,40)[1],"normal comparison");
const normal=z=>scale(score(1n,scale(mul(z,z),1n,2n)).a,1n,2n);
const far=normal(frac(14,5));
let minimum=N,finite=0,large=0;
for(let i=32n;i<80n;i++){
  const lo=frac(i,80n),hi=frac(i+1n,80n);
  const goal=score(1n,add(frac(1,2),lo)).a[1];
  for(let k=2n;k<200n;k++){
    const K=frac(k-1n,2n);
    const v=add(scale(hi,1n,2n),sqrt(mul(hi,add(K,scale(hi,1n,4n)))));
    const lower=score(k,add(frac(k,2n),v)).a[0];
    check(lower>goal,"finite inequality "+i+" "+k);
    if(lower-goal<minimum)minimum=lower-goal;
    finite++;
  }
  const bound=add(sqrt(hi),scale(hi,1n,20n));
  const lower=scale(sub(normal(bound),far),3n,4n)[0];
  check(lower>goal,"infinite range inequality "+i);
  if(lower-goal<minimum)minimum=lower-goal;
  large++;
}
check(minimum>frac(1,500)[1],"minimum gap");
console.log("157Q tail PASS",{finite,large,minimum:String(minimum)});
