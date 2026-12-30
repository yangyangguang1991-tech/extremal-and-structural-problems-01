'use strict';
// Node.js, BigInt only for all interval endpoints. Index arithmetic is exact.
const N=640, digits=160, M=10n**BigInt(digits);
function check(ok,s){if(!ok)throw new Error(s)}
const floor=(n,d)=>{check(d>0n,'positive denominator');return n>=0n?n/d:-((-n+d-1n)/d)};
const ceil=(n,d)=>-floor(-n,d);
const point=n=>[n,n];
const Z=n=>{if(typeof n==='number')check(Number.isSafeInteger(n),'exact index');return point(BigInt(n)*M)};
const min=(x,y)=>x<y?x:y, max=(x,y)=>x>y?x:y;
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[1],-a[0]], sub=(a,b)=>plus(a,neg(b));
function mul(a,b){
 let p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];
 return [floor(min(min(p,q),min(r,s)),M),ceil(max(max(p,q),max(r,s)),M)];
}
const quotient=(a,b)=>{check(b[0]>0n,'positive interval divisor');return mul(a,[floor(M*M,b[1]),ceil(M*M,b[0])])};
const scale=(a,n,d=1)=>{let k=BigInt(n),D=BigInt(d);return k<0n?neg(scale(a,-k,D)):[floor(a[0]*k,D),ceil(a[1]*k,D)]};
const bound=a=>max(a[1],-a[0]);
const sum=a=>a.reduce(plus,Z(0));
const rad=(a,e)=>[a[0]-e,a[1]+e];
const pow=ex=>10n**BigInt(digits-ex);
const absError=pow(120);
function dec(x){if(x<0n)return '-'+dec(-x);return x/M+'.'+String(x%M).padStart(digits,'0')}
function printI(name,a,n=100){
 const p=pow(n);
 console.log(name+' in ['+dec(floor(a[0],p)*p).slice(0,-digits+n)+', '+dec(ceil(a[1],p)*p).slice(0,-digits+n)+']');
}
function atanReciprocal(n){
 let S=Z(0),q=BigInt(n);
 for(let j=0;j<145;j++){
  S=plus(S,scale(Z(j%2?-1:1),1,BigInt(2*j+1)*q));
  q*=BigInt(n*n);
 }
 return rad(S,1n); // first omitted term < 10^-160, n>=5
}
const pi=sub(scale(atanReciprocal(5),16),scale(atanReciprocal(239),4));
function spectrum(c,d){
 const k=mul(c,c),p=[Z(0), Z(1)];
 check(k[0]>0n&&k[1]<2n*M&&d[0]>0n&&d[1]<M,'spectral box');
 for(let n=1;n<N;n++){
  let V=plus(mul(sub(Z(n*(n-1)),d),p[n]),mul(k,sub(p[n-2]||Z(0),scale(p[n-1],2))));
  p[n+1]=scale(V,1,2*n*(n+1));
 }
 for(let n=1;n<=16;n++){
  check(bound(p[n])<=M && bound(p[n])*5n**BigInt(n)<=4n*3n**BigInt(n)*M,'initial p bound');
 }
 check(p.slice(2).reduce((r,a)=>r+bound(a),0n)+absError<M,'positive solution');
 const S=rad(sum(p),absError),D=rad(sum(p.map((a,n)=>scale(a,n))),absError);
 const K=quotient(rad(sum(p.map((a,n)=>scale(a,2,n+1))),absError),S);
 const F=sub(mul(mul(c,k),mul(K,K)),scale(mul(pi,d),2));
 return {D,F,K,S,p,k};
}

function certify(cBar,dBar,side){
 const c=point(cBar*pow(100)),d=[(dBar-8n)*pow(100),(dBar+8n)*pow(100)];
 const lo=spectrum(c,point(d[0])),hi=spectrum(c,point(d[1]));
 check(lo.D[0]>0n&&hi.D[1]<0n,'derivative signs');
 const {F}=spectrum(c,d);
 check(scale(F,side)[0]>0n,'equation sign');
 return {c,d};
}
check(10n*BigInt(N+3)*3n**BigInt(N+1)*10n**120n < 5n**BigInt(N+1),'power tail');
check(5n**291n>10n**160n,'arctan tail');
const L=certify(13153545383079367640423792917213896429692980687232849431101565410956615410460476459480888411892771277n,6028019066071623535136263075281386365827133308759626643404137885866432360117305926153554836112580975n,-1);
const R=certify(13153545383079367640423792917213896429692980687232849431101565410956615410460476459480888411894771277n,6028019066071623535136263075281386365827133308759626643404137885866432360117305926153554836108294140n,1);
const c=[L.c[0],R.c[1]], d=[R.d[0],L.d[1]];
printI('c',c);printI('d',d);
const {p,k,S,K}=spectrum(c,d);
printI('K',K); printI('a',scale(c,2));

function oddSolution(){
 const q=[Z(1),Z(0)],b=[Z(1)],w=[Z(1)];
 for(let n=1;n<N;n++){
  let V=plus(mul(sub(Z(n*(n-1)),d),q[n]),mul(k,sub(q[n-2]||Z(0),scale(q[n-1],2))));
  const logSource=scale(mul(d,sub(scale(p[n+1],2*(2*n+1)),scale(p[n],2*n-1))),1,2);
  q[n+1]=scale(plus(V,logSource),1,2*n*(n+1));
 }
 for(let n=0;n<=16;n++)check(bound(q[n])<=2n*M,'initial q bound');
 for(let n=1;n<=N;n++){
  b[n]=scale(plus(mul(sub(Z((2*n-1)*(2*n-2)),plus(k,d)),b[n-1]),mul(k,b[n-2]||Z(0))),1,2*n*(2*n+1));
  w[n]=scale(w[n-1],2*n-1,8*n); // coefficient of (1-u/4)^(-1/2)
 }
 const half=a=>a.map((x,n)=>scale(x,1,2n**BigInt(n)));
 const P=half(p),Q=half(q),U=half(half(b));
 const atOne=a=>rad(sum(a),absError);
 const C=quotient(sub(scale(atOne(U),1,2),mul(S,atOne(Q))),atOne(P));
 check(bound(C)<4n*M&&bound(S)<2n*M,'matching bounds');
 const A=P.map((r,n)=>plus(mul(C,r),mul(S,Q[n]))),B=P.map(r=>scale(mul(mul(S,d),r),-1,2));
 return {A,B,U,w,C};
}
function convolve(a,b){
 let r=Array(N+1);
 for(let i=0;i<=N;i++){
  let s=Z(0);
  for(let j=0;j<=i;j++)s=plus(s,mul(a[j],b[i-j]));
  r[i]=s;
 }
 return r;
}
const {A,B,U,w,C}=oddSolution();
printI('C',C);
const center=convolve(convolve(U,U),w);
const weight=convolve(w,w.map((_,n)=>scale(Z(n+1),1,2n**BigInt(n))));
const AA=convolve(convolve(A,A),weight);
const AB=convolve(convolve(A,B),weight);
const BB=convolve(convolve(B,B),weight);
let I=Z(0);
for(let n=0;n<=N;n++){
 const j=2*n+1;
 I=plus(I,scale(center[n],1,2*j));
 I=plus(I,scale(AA[n],1,j));
 I=plus(I,scale(AB[n],-4,j*j));
 I=plus(I,scale(BB[n],8,j*j*j));
}
I=rad(I,absError);
const result=quotient(pi,scale(mul(c,I),2));
printI('I',I);printI('c_0',result);
const expected=11419060252417654773409986332684047n;
check(result[0]>expected*pow(34)&&result[1]<(expected+1n)*pow(34),'claimed decimal enclosure');

check(4000n*BigInt(N+2)**4n*10n**120n<2n**BigInt(N+1),'convolution tail');
const square0=convolve(U,U);
const factor=w.map((_,n)=>scale(Z(n+1),1,2n**BigInt(n)));
const a2=convolve(convolve(A,A),factor);
const ab=convolve(convolve(A,B),factor);
const b2=convolve(convolve(B,B),factor);
let interior=Z(0);
for(let n=0;n<=N;n++){
 const m=n+1;
 interior=plus(interior,scale(square0[n],1,2*(2*n+1)));
 interior=plus(interior,scale(a2[n],1,2*m));
 interior=plus(interior,scale(ab[n],-1,m*m));
 interior=plus(interior,scale(b2[n],1,m*m*m));
}
interior=rad(interior,absError);
const exterior=sub(I,interior);
check(interior[0]>0n && exterior[0]>0n,'both masses positive');
const loss=scale(mul(mul(pi,pi),quotient(exterior,I)),1,24);
const JJ=scale(mul(c,I),4), Jout=scale(mul(c,exterior),4);
const term=mul(JJ,loss);
printI('J',JJ);printI('Jout',Jout);printI('relative',loss);printI('coefficient',term);
for(const a of [result,JJ,Jout,loss,term])check(a[1]-a[0]<pow(90)&&floor(a[0],pow(90))===floor(a[1],pow(90)),'ninety shared places');
console.log('All rational interval tests passed.');
