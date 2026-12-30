'use strict';
// Independent outward sums for the four weighted integrals in 215.
// x=n+r^6/2 or n+1-r^6/2. The first and last positive cells at
// each integer use the integrated logarithm, not a sampled endpoint.
const assert=require('node:assert/strict');
const Q=10n**32n,m=384n,N=1280n;
const P=314159265358979323846264338327950n;
const lo=(a,b)=>a<0n?(a-b+1n)/b:a/b,hi=(a,b)=>-lo(-a,b);
const mx=(x,y)=>x>y?x:y,mn=(x,y)=>x<y?x:y;
const mult=(x,y)=>hi(x*y,Q);
function atan(a,n){
 let l=0n,h=0n,R=Q*10n**5n;
 for(let j=0n;j<n;j++){
  const d=a**(2n*j+1n)*(2n*j+1n);
  const v=(j%2n?-R:R);
  l+=lo(v,d);h+=hi(v,d);
 }
 const e=hi(R,a**(2n*n+1n)*(2n*n+1n));
 return [l-e,h+e];
}
const A=atan(5n,32n),B=atan(239n,10n);
assert(16n*A[0]-4n*B[1]>P*100000n&&16n*A[1]-4n*B[0]<(P+1n)*100000n);
function log12(x,y){
 assert(x>=y&&x<=2n*y);
 const r=hi((x-y)*Q,x+y),z=mult(r,r);
 let out=0n,t=r;
 for(let i=1n;i<77n;i+=2n){out+=hi(2n*t,i);t=mult(t,z);}
 return out+3n*t;
}
const log2=log12(2n,1n);
function logUp(x,y){
 assert(x>=y&&y>0n);
 let a=0n;
 while(x>2n*y){y*=2n;a+=log2;}
 return a+log12(x,y);
}
function cube(n){
 if(!n)return 0n;
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/3));
 for(;;){const y=(2n*x+n/(x*x))/3n;if(y>=x)break;x=y;}
 assert(x**3n<=n&&(x+1n)**3n>n);return x+1n;
}
const den=2n*m**6n;
function point(i){
 if(i===0n)return [0n,0n,Q,Q];
 if(i===m)return [Q,Q,0n,0n];
 const x=P*i**6n/den;
 let t=1n,S=0n,C=0n;
 // Each term is evaluated as a single rational. The argument error is
 // at most two units. The exponential remainder here is below one unit.
 for(let j=0n;j<44n;j++){
  if(j)t*=j;
  const term=(j%4n<2n?1n:-1n)*x**j*Q/(t*Q**j);
  if(j%2n)S+=term;else C+=term;
 }
 assert(x**44n*Q<44n*t*Q**44n);
 return [S-28n,S+28n,C-28n,C+28n];
}
const trig=[],logs=[],atMid=[];
for(let i=0n;i<=m;i++){
 const pair=point(i);trig.push(pair);
 logs.push(i?logUp(Q,pair[0]):6n*logUp(m,1n)+2n*Q);
}
for(let n=0n;n<N;n++)atMid.push(logUp((P+1n)*(2n*n+1n),2n*Q));
const totals=[0n,0n,0n,0n];
for(let n=0n;n<N;n++)for(const left of [true,false])for(let i=0n;i<m;i++){
 const j=i+1n,a=i**6n,b=j**6n;
 const x=(left?den*n+a:den*(n+1n)-b),y=x+b-a;
 const s=lo(P*x,den),t=hi((P+1n)*y,den);
 const [sl,,,ch]=trig[i],[sj,sh,cl]=trig[j];
 let K,k,L,J,V;
 if(!n&&left){
  k=lo(Q*sj,t);K=i?mn(Q,hi(Q*trig[i][1],s)):Q;
  L=logUp(Q,k);
  // Integrated Taylor bound on -sinc'(t), increasing on [0,pi/2].
  J=hi(t,3n)-lo(t**3n,30n*Q*Q)+hi(t**5n,840n*Q**4n)+68n*Q/10000n;
  V=169n*Q/1000n;
 }else{
  k=lo(Q*sl,t);K=mn(Q,hi(Q*sh,s));
  // Concavity of log, tangent at n+1/2. For the first few periods
  // enclose the logarithm by its atanh series directly.
  L=logs[i]+(n<8n?logUp(t,Q):atMid[n]+hi((2n*y-(2n*n+1n)*den)*Q,(2n*n+1n)*den));
  const c=left?cl:-ch,d=left?ch:-cl;
  const u=lo((c-K)*Q,c<K?s:t),v=hi((d-k)*Q,d>k?s:t);
  J=mx(-u,v)+mn(68n*Q/10000n,hi(54n*Q*Q,1000n*s));
  const R=lo(k,2n)+lo(u*Q,u<0n?s:t),T=hi(K,2n)+hi(v*Q,v>0n?s:t);
  V=mx(-R,T)+mn(135n*Q/100000n,hi(135n*Q*Q,10000n*s));
 }
 assert(L>=0n&&L<=50n*Q&&K>=k&&sj>0n);
 const eta=hi(L,50n),exp=Q+eta+hi(3n*eta*eta,4n*Q);
 const U=hi((1055n*Q**2n/1000n-k*k)*Q,s*s+16n*Q**2n/100n);
 const L2=mult(L,L);
 totals[0]+=(b-a)*mult(mult(mult(K,K),exp),L2);
 totals[1]+=(b-a)*mult(U,L2);
 const V1=mult(V,67n*Q/10n+2n*L);
 totals[2]+=(b-a)*mult(V1,V1);
 // The Jacobian cancels four of the five powers of r in the weighted sum.
 const Y=hi(t*2n*b*Q,sj*den);
 totals[3]+=3n*(j*j-i*i)*cube(hi(J**8n*Y**2n,Q**7n));
}
const scale=10n**7n;
const finite=totals.map((v,i)=>hi(v*scale,Q*(i===3?m**2n:m**6n)));
// For n>=1280: log(pi*n)<=log(pi*1280)+log(n/1280), use 8.31 at the endpoint.
// The dx cell means for (c+d*L)^2 are bounded by (c+d*(B+2))^2.
// Integrate the decreasing majorant from 1279. Use 1/(alpha-1)<=50/49.
const P2=314n*314n;
assert(logUp((P+1n)*N,Q)<=831n*Q/100n);
function tail(c,d,fac,e) {
 const Y=100n*c+1031n*d;
 // upper integral of (Y/100+d*log(x/1279))^2.
 const poly=Y*Y*49n**2n+2n*Y*d*100n*50n*49n+2n*d*d*10000n*2500n;
 return hi(2n*scale*fac*e*poly*50n,1000000n*P2*(N-1n)*49n**3n);
}
// fac is 1000 times the multiplier. For the third estimate
// c=67 and d=20, so divide by 100 after taking the square.
const tails=[tail(0n,1n,1000n,1200n),tail(0n,1n,1055n,1000n),
 hi(tail(67n,20n,265n,1000n),100n),hi(8n*scale*10000n,P2*(N-1n))];
assert(1200n*(5000n-831n)>5000000n);
const upper=finite.map((v,i)=>v+tails[i]);
const data={periods:Number(N),steps:Number(m),cells:Number(2n*N*m),scale:Number(scale),
            finite:finite.map(Number),tails:tails.map(Number),upper:upper.map(Number)};
console.log(JSON.stringify(data,null,2));
assert(upper.every((v,i)=>v<[8800000n,27000000n,65000000n,8000000n][i]));
