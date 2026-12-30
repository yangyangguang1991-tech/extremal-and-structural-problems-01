"use strict";
// 158B. Based on 157L and 157A. All interval endpoints are integers in units of 1e-36.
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

// All mass calculations normalize at a mode. ratio(j)=w[j+1]/w[j],
// returned as a pair of nonnegative integers. Ratios are nonincreasing.
function weights(mode,ratio){
  const m=Number(mode);
  check(Number.isSafeInteger(m)&&m>=0&&m<200000,"mode");
  const f=[]; f[m]=one;
  let sum=one;
  for(let i=m-1;i>=0;i--){
    const [a,b]=ratio(BigInt(i));
    check(a>=b&&b>0n,"left recursion");
    f[i]=scale(f[i+1],b,a);sum=add(sum,f[i]);
  }
  for(let i=m;;i++){
    check(i<250000,"series length");
    const [a,b]=ratio(BigInt(i));
    check(0n<a&&a<=b,"right recursion");
    if(f[i][1]<1000000n && 100n*a<99n*b){
       const tail=ceil(f[i][1]*a,b-a);
       return {f,sum:[sum[0],sum[1]+tail],tail};
    }
    f[i+1]=scale(f[i],a,b);sum=add(sum,f[i+1]);
  }
}
// P(Poisson(num/den) < k).
function poisson(num,den){
  const v=weights(num/den,j=>[num,den*(j+1n)]);
  let a=integer(0); const prefix=[a];
  for(const b of v.f){a=add(a,b);prefix.push(a);}
  return k=>k<prefix.length ? div(prefix[k],v.sum) : [div(a,v.sum)[0],N];
}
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

function quantile(p,level){
  let l=1n,r=BigInt(p)*3n*N;
  const cdf=x=>poisson(x,N)(p);
  check(cdf(l)[0]>level[1]&&cdf(r)[1]<level[0],"bracket");
  for(let j=0;j<80;j++){
    const mid=(r+l)/2n, z=cdf(mid);
    if(z[0]>level[1])l=mid;
    else if(z[1]<level[0])r=mid;
    else break;
  }
  check(r-l<10n**17n,"quantile width");
  return [l,r];
}
function joint(p,a,b,x,y){
  const P=BigInt(p),v=weights((P-1n)*a/(b-a),j=>[(P+j)*a,(j+1n)*b]);
  const c=level=>{
    const low=poisson(level[1]*b,N*(b-a)),high=poisson(level[0]*b,N*(b-a));
    return j=>[low(p+j)[0],high(p+j)[1]];
  }
  let w=integer(0),A=c(x),B=c(y);
  for(let j=0;j<v.f.length;j++) w=add(w,mul(v.f[j],mul(A(j),B(j))));
  return div([w[0],w[1]+v.tail],v.sum);
}
// Normal tail product plus integral of Plackett's density. z^2=1/q.
function normal(q,a,b,prob){
  let dp=1n,dp1=0n,dp2=0n,den=1n,powA=a,powB=b,w=integer(0);
  for(let m=0n;m<512n;m++){
    // dp = q^m m! [v^m] exp(-v/(q(1-v)))/sqrt(1-v^2)
    const value=frac((dp<0n?-dp:dp)*powA,den*powB*(m+1n));
    w=add(w,dp<0n?neg(value):value);
    const dn=(q*m-1n)*(dp+q*m*dp1)-q*q*q*m*(m-1n)**2n*dp2;
    dp2=dp1;dp1=dp;dp=dn;
    den*=q*(m+1n);powA*=a;powB*=b;
  }
  check(5n*a<=4n*b,"s range");
  // Cauchy on |v|=0.9, supremum < 7, s/0.9 <= 8/9.
  const err=ceil(N*63n*8n**512n,9n**512n);
  w=[w[0]-err,w[1]+err];
  return add(mul(prob,sub(one,prob)),div(mul(w,expNeg(frac(1,q))),scale(pi,2n)));
}
function leading(q,a,b){
  const s=frac(a,b),r=add(one,s),u=sub(one,s);
  const E=expNeg(frac(b,2n*q*(b-a)));
  const g=div(mul(E,E),mul(scale(pi,2n),sqrt(mul(u,r))));
  return div(mul(g,mul(mul(s,u),add(sub(integer(5),s),scale(r,1n,q)))),scale(mul(r,r),9n));
}
function decimal(u,digits){
 const grid=10n**BigInt(36-digits);
 const render=x=>x.toString().padStart(digits+1,"0").replace(new RegExp("(.{"+digits+"})$"),".$1");
 return render(u[0]/grid)+"-"+render(ceil(u[1],grid));
}

let tests=0;
for(let q of [4n,1n]){
 const prob=scale(score(1n,frac(1n,2n*q)).a,1n,2n);
 const cases=[[1n,5n],[1n,2n],[4n,5n]].map(([a,b])=>[a,b,normal(q,a,b,prob),leading(q,a,b)]);
 for(let p of [4,16,64,256,1024]){
  const x=quantile(p,prob),y=quantile(p,sub(one,prob));
  for(const [a,b,G,C] of cases){
    const J=joint(p,a,b,x,y),gap=sub(G,J);
    check(gap[0]>0n,"ordering");
    const R=div(scale(gap,BigInt(2*p)),C);
    check(R[1]-R[0]<10n**25n,"precision");
    if(p===1024)check(R[0]>frac(99,100)[1]&&R[1]<frac(101,100)[0],"large-d");
    console.log(2*p,String(q),a+"/"+b,decimal(J,13),decimal(R,9));tests++;
  }
 }
}
console.log("158B mixture PASS",tests);