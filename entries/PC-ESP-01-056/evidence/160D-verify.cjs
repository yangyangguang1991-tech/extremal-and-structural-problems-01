"use strict";
// 160D. Interval helpers and gamma quantile from 158B-mixture. All interval endpoints are integers in units of 1e-36.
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
function decimal(u,digits){
 const grid=10n**BigInt(36-digits);
 const render=x=>x.toString().padStart(digits+1,"0").replace(new RegExp("(.{"+digits+"})$"),".$1");
 return render(u[0]/grid)+"-"+render(ceil(u[1],grid));
}


// E(a(K)b(n-K)) for K binomial with odds A/B.
// Normalize at a mode. The two discarded tails use monotonicity.
// All signed test values are bounded in magnitude by one.
function binom(n,A,B,a,b){
 const m=Number(BigInt(n+1)*A/(A+B));
 let z=one,v=mul(a[m],b[n-m]),rest=0n;
 for(let step of [-1,1]){
   let w=one;
   for(let i=m;0<=i+step&&i+step<=n;i+=step){
     let num=step>0?BigInt(n-i)*A:BigInt(i)*B;
     let den=step>0?BigInt(i+1)*B:BigInt(n-i+1)*A;
     check(num<=den&&num>0n,"binomial mode");
     w=scale(w,num,den);
     if(w[1]<100000n){rest+=w[1]*BigInt(step>0?n-i:i);break}
     z=add(z,w);v=add(v,mul(w,mul(a[i+step],b[n-i-step])));
   }
 }
 return mul([v[0]-rest,v[1]+rest],div(one,[z[0],z[1]+rest]));
}

function chain(p,m,a,b,c,d){
 // r=a/b, t=c/d. A/Q and B/Q are r/(1-r) and t/(1-t).
 const P=BigInt(p),A=a*(d-c),B=c*(b-a),Q=(b-a)*(d-c),T=A+B+Q;
 const law=weights((P-1n)*(A+B)/Q,j=>[(P+j)*(A+B),(j+1n)*T]);
 function sign(num){
   let l=poisson(m[1]*num,N*Q),u=poisson(m[0]*num,N*Q);
   return law.f.map((_,j)=>[2n*l(p+j)[0]-N,2n*u(p+j)[1]-N]);
 }
 const left=sign(Q+A),right=sign(Q+B),mid=sign(T);
 let total=integer(0),rest=law.tail;
 for(let n=0;n<law.f.length;n++){
   if(law.f[n][1]<100000n){rest+=law.f[n][1];continue}
   const k=binom(n,A,B,left,right);
   total=add(total,mul(law.f[n],mul(mid[n],k)));
 }
 check(total[0]>rest,'positive signed third moment');
 return div([total[0]-rest,total[1]+rest],scale(law.sum,4n));
}

function asymptotic(p,a,b,c,d){
 let k=frac(4n*a*c,3n*(b*d+a*c)),t=scale(pi,2n);
 let root=sqrt(frac((b-a)*(d-c),BigInt(p)*(b+a)*(d+c)));
 return div(mul(k,root),mul(t,sqrt(t)));
}
let count=0;
for(let p of [1,4,16,64,256,1024]){
 const m=quantile(p,frac(1,2));
 for(let [a,b,c,d] of [[1n,4n,1n,4n],[1n,5n,1n,2n],[1n,2n,1n,2n]]){
  let D=chain(p,m,a,b,c,d),C=asymptotic(p,a,b,c,d),ratio=div(D,C);
  check(ratio[1]-ratio[0]<10n**24n,'precision');
  console.log(2*p,a+'/'+b,c+'/'+d,decimal(D,13),decimal(ratio,9));
  count++;
 }
}
console.log('PASS exact intervals',count);
