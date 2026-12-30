"use strict"
function ok(t) { if(!t)throw Error("test failed") }
function C(n,j){
 if(j<0 || j>n)return 0n
 let c=1n
 for(let k=1;k<=Math.min(j,n-j);k++)c=c*BigInt(n-k+1)/BigInt(k)
 return c
}
const pow=(a,b)=>BigInt(a)**BigInt(b)
const abs=x=>x<0n?-x:x
const add=L=>L.reduce((a,b)=>a+b,0n)
const l=[1n,2n,6n,9n],v=[[-1,-1],[0,-1],[0,0],[-1,1]]
const s=add(l)
function trial(n){
 const M=pow(12,n),den=s*M
 let mix=0n,upper=0n,sum=0n,blocks=0,Derr=0n,counts=l.map(()=>0n)
 function P(i,j){
   if(i<0||j<0||i>n||j>n)return 0n
   return C(n,i)*C(n,j)*pow(2,i)*pow(3,j)
 }
 for(let a=-1;a<=n;a++)for(let b=-1;b<=n+1;b++){
    const d=v.map(([x,y])=>C(n,a-x)*C(n,b-y)),D=add(d)
    const Q=v.map(([x,y])=>P(a-x,b-y)),T=add(Q.map((t,i)=>t*l[i]))
    let eig=pow(2,a+1)*pow(3,b+1)
    ok(T===eig*D)
    if(D>0n){Derr+=eig;blocks++}
    sum+=T
    for(let i=0;i<l.length;i++){
       ok(l[i]*Q[i]===eig*d[i])
       ok(l[i]*Q[i]*D===T*d[i])
       counts[i]+=Q[i]
       mix+=l[i]*abs(s*Q[i]-T)
       upper+=2n*l[i]*s*abs(Q[i]-P(a,b))
    }
 }
 ok(counts.every(x=>x===M)&&sum===den&&mix<=upper)
 ok(Derr*pow(3,n)<=BigInt(n+1)*pow(2,n)*den)
 let num=Number(mix)/Number(s*den)
 console.log([n,blocks,num,Number(Derr)/Number(den)])
}
for(let n of [1,2,4,8,16,32,64,128])trial(n)
let good=new Set(),other=new Set()
for(let i=-12;i<=12;i++)for(let j=-12;j<=12;j++){
   let z=pow(2,i+12)*pow(3,j+12)
   for(let a of [1n,2n])good.add(a*z)
   other.add(5n*z)
}
for(let z of other)ok(!good.has(z))
