// Closed intervals use BigInt endpoints with denominator 10^105.
// Compare the series integral and Stieltjes transform after normalization.
'use strict'
// node verify-126.cjs

const decimals=105,D=10n**BigInt(decimals)
function divFloor(n,d){if(d<=0n)throw Error('positive denominator required');return n>=0n?n/d:-((-n+d-1n)/d)}
const divCeil=(n,d)=>-divFloor(-n,d)
const fixed=x=>[x,x]
const nI=n=>fixed(BigInt(n)*D)
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]]
const minus=(a,b)=>[a[0]-b[1],a[1]-b[0]]
function prod(a,b){
 if(a[0]<0n||b[0]<0n)throw Error('multiplication outside domain')
 return [a[0]*b[0]/D,divCeil(a[1]*b[1],D)]
}
const ratio=(a,b)=>{
 if(a[0]<0n||b[0]<=0n)throw Error('division outside domain')
 return [a[0]*D/b[1],divCeil(a[1]*D,b[0])]
}
const scale=(a,n,d=1)=>[divFloor(a[0]*BigInt(n),BigInt(d)),divCeil(a[1]*BigInt(n),BigInt(d))]
function sqrtF(n){
 if(n<0n)throw Error('negative radicand')
 let a=n,b=(n+1n)/2n
 while(b<a){a=b;b=(a+n/a)/2n}
 return a
}
function root(a){
 let u=sqrtF(a[0]*D),v=sqrtF(a[1]*D)
 if(u*u>a[0]*D||(u+1n)**2n<=a[0]*D||v*v>a[1]*D||(v+1n)**2n<=a[1]*D)throw Error('square root check failed')
 return [u,v+1n]
}
const one=nI(1),zero=nI(0),sq=x=>prod(x,x),error=x=>[-x[1],x[1]]
function atanInv(n){
 let p=scale(one,1,n),s=zero
 for(let j=0;j<100;j++){
 let z=scale(p,1,2*j+1)
 s=j%2?minus(s,z):plus(s,z)
 p=scale(p,1,n*n)
 }
 return plus(s,error(p))
}
const PI=minus(scale(atanInv(5),16),scale(atanInv(239),4))
// log(h) = 6 atanh(1/3) + 2 atanh((h/8-1)/(h/8+1)).
function atanhSmall(t){
 if(t[1]>=D)throw Error('atanh outside domain')
 let q=sq(t),p=t,s=zero
 for(let j=0;j<120;j++){
 s=plus(s,scale(p,1,2*j+1));p=prod(p,q)
 }
 return plus(s,error(ratio(p,minus(one,q))))
}
function elog(h){
 let q=scale(h,1,8)
 return plus(scale(atanhSmall(scale(one,1,3)),6),scale(atanhSmall(ratio(minus(q,one),plus(q,one))),2))
}
function elliptic(k){
 let m=sq(k),d=minus(one,m),p=one,K=one,E=one
 for(let j=1;j<2900;j++){
 p=scale(prod(m,p),(2*j-1)*(2*j-1),(2*j)*(2*j))
 K=plus(K,p)
 E=minus(E,scale(p,1,2*j-1))
 }
 let err=error(ratio(prod(m,p),d))
 K=scale(prod(plus(K,err),PI),1,2)
 E=scale(prod(plus(E,err),PI),1,2)
 let b=scale(K,1,2),a=prod(k,b),X=sq(a),Y=sq(b)
 let A=prod(b,minus(scale(E,2),prod(d,K))),c=prod(K,minus(K,E))
 return {K,E,a,b,X,Y,A,c}
}
function grad(T,y){
 let {X,Y,c,a,b}=T,r=sq(y),x=ratio(r,X),z=ratio(r,Y)
 if(x[1]>=D||z[1]>x[0])throw Error('series domain')
 let p=one,q=one,s=zero,N=530,P=[D],Q=[D],U=[D],V=[D]
 for(let j=1;j<=N;j++){
 p=scale(prod(p,x),2*j-1,2*j);q=scale(prod(q,z),2*j-1,2*j)
 P.push(p[0]);Q.push(q[0]);U.push(p[1]);V.push(q[1])
 }
 for(let j=0;j<N;j++){
 let lo=0n,hi=0n
 for(let i=0;i<=j;i++){lo+=P[i]*Q[j-i];hi+=U[i]*V[j-i]}
 let d=[lo/D,divCeil(hi,D)]
 let t=prod(d,plus(scale(c,1,2*j+1),scale(r,4,2*j+3)))
 s=j%2?minus(s,t):plus(s,t)
 }
 let power=one
 for(let j=0;j<N;j++)power=prod(power,x)
 let tail=ratio(prod(plus(c,scale(r,4)),power),minus(one,x))
 return minus(prod(ratio(y,prod(a,b)),plus(s,error(tail))),PI)
}
function gap(T,y){
 let {X,Y,A}=T,u=root(plus(X,sq(y))),w=root(plus(Y,sq(y)))
 let h=ratio(plus(u,w),root(minus(Y,X)))
 return minus(prod(A,elog(h)),scale(prod(u,w),2))
}
function str(n){
 let t=(n<0n?-n:n).toString().padStart(decimals+1,'0')
 return (n<0n?'-':'')+t.slice(0,-decimals)+'.'+t.slice(-decimals)
}
function parse(s){
 let [x,y='']=s.split('.')
 if(y.length>decimals)throw Error('too many decimal places')
 return BigInt(x+y.padEnd(decimals,'0'))
}

function direct(T,k,y){
 let {X,Y,b}=T,m=sq(k),r=sq(y)
 let h=ratio(X,plus(X,r)),d=minus(one,h),p=one,power=one,g=ratio(one,root(d)),sum=zero
 for(let j=0;j<2900;j++){
  sum=plus(sum,prod(prod(power,p),g))
  g=ratio(minus(p,prod(d,g)),h)
  p=scale(p,2*j+1,2*j+2)
  power=prod(power,m)
 }
 let tail=ratio(power,prod(d,minus(one,m)))
 let fac=ratio(prod(d,prod(root(plus(X,r)),root(plus(Y,r)))),prod(b,y))
 return minus(prod(fac,plus(sum,error(tail))),nI(2))
}
function check(pass,label){if(!pass)throw Error(label)}
function intersects(a,b){return a[0]<=b[1]&&b[0]<=a[1]}

const k1=parse('0.9667391837582572284185645106340878451672226675269365483531022606354')
const k2=parse('0.9667391837582572284185645106340878451672226675269365483531022606554')
const y1=parse('1.1308966152526919368284582007961100437427542356026794814845501492345')
const y2=parse('1.1308966152526919368284582007961100437427542356026794814845501492745')
const A0=parse('2.73512413510472045520855936839347362945977460429106843944999838')

check(k1>0n&&k1<k2&&k2<D&&y1>0n&&y1<y2,'invalid input')
let bounds=[]
for(let v of [k1,k2]){
 const k=fixed(v),T=elliptic(k)
 bounds.push(T.A)
 const g1=grad(T,fixed(y1)), g2=grad(T,fixed(y2))
 const h1=direct(T,k,fixed(y1)),h2=direct(T,k,fixed(y2))
 const t=gap(T,[y1,y2])
 check(g1[1]<0n&&g2[0]>0n,'first enclosure failed')
 check(h1[1]<0n&&h2[0]>0n,'second enclosure failed')
 check(intersects(g1,minus(prod(plus(h1,nI(2)),PI),scale(PI,2))),'left gradients disagree')
 check(intersects(g2,minus(prod(plus(h2,nI(2)),PI),scale(PI,2))),'right gradients disagree')
 check(v===k1?t[1]<0n:t[0]>0n,'uncertified sign of potential difference')
 console.log('k',str(v))
 for(let [label,I] of Object.entries({A:T.A,g1,g2,h1,h2,gap:t})){
  console.log(label,...I.map(str))
 }
}
const width=D/(10n**62n)
check(bounds[0][0]>A0&&bounds[0][1]<bounds[1][0]&&bounds[1][1]<A0+width,'mass interval is outside bounds')
console.log('verified',str(A0),'< A* <',str(A0+width))
