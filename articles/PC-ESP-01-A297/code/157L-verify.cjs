"use strict";
// 157L. All interval endpoints are integers in units of 1e-36.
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
function median(p){
  // The sign tests also certify the two ends of the initial bracket.
  let l=BigInt(p-1)*N+1n,r=BigInt(p)*N;
  const cdf=x=>poisson(x,N)(p);
  check(cdf(l)[0]>N/2n&&cdf(r)[1]<N/2n,"initial median");
  for(let j=0;j<76;j++){
    const mid=(r+l)/2n;
    const z=cdf(mid);
    if(z[0]>N/2n)l=mid;
    else if(z[1]<N/2n)r=mid;
    else break;
  }
  check(r-l<10n**16n,"median width");
  return [l,r];
}
// For s=a/b, N has negative binomial shape p and success probability 1-s.
// Given N=j, the two independent Gamma tails equal P(Poisson(x/(1-s))<p+j).
function direct(p,a,b,med){
  const P=BigInt(p);
  const negbin=weights((P-1n)*a/(b-a),j=>[(P+j)*a,(j+1n)*b]);
  const lo=poisson(med[1]*b,N*(b-a)),hi=poisson(med[0]*b,N*(b-a));
  let z=integer(0);
  for(let j=0;j<negbin.f.length;j++){
    const tail=[lo(p+j)[0],hi(p+j)[1]];
    z=add(z,mul(negbin.f[j],mul(tail,tail)));
  }
  return div([z[0],z[1]+negbin.tail],negbin.sum);
}
function decimal(u,digits){
 const grid=10n**BigInt(36-digits);
 const render=x=>x.toString().padStart(digits+1,"0").replace(new RegExp("(.{"+digits+"})$"),".$1");
 return render(u[0]/grid)+"-"+render(ceil(u[1],grid));
}
const cases=[[80n,1601n,40n],[20n,101n,10n],[1n,2n,0n],[3n,5n,3n],[4n,5n,2n]];
let tests=0;
for(let p of [4,16,64,256,1024,4096]){
 const med=median(p);
 for(const [a,b,c] of cases){
   const s=frac(a,b);let G;
   if(c===0n){check(b===2n*a,"asin(1/2)");G=frac(1,3);}
   else {check(a*(c*c+1n)===2n*c*b,"arcsine identity");G=add(frac(1,4),div(atanInv(c),pi));}
   const r=add(one,s);
   const pref=div(mul(mul(s,sub(integer(5),s)),sqrt(div(sub(one,s),r))),scale(mul(pi,mul(r,r)),18n));
   const actual=direct(p,a,b,med), gap=sub(G,actual);
   check(gap[0]>0n&&actual[0]>N/4n&&actual[1]<N/2n,"gap");
   const relative=div(scale(gap,BigInt(2*p)),pref);
   check(relative[1]-relative[0]<10n**24n,"interval width");
   console.log(2*p,a+"/"+b,decimal(actual,13),decimal(relative,9));
   tests++;
 }
}
console.log("157L PASS",tests);