'use strict'
// Independent check for the inclusive odd budget. No saved tree is used.
const check=require('node:assert/strict')
const M=100000000
function gcd(a,b){while(b){let z=a%b;a=b;b=z} return a}
function up(x,y){
 const t=Math.floor((x+y-1)/y)
 check(Number.isSafeInteger(t*y)&&(t-1)*y<x&&x<=t*y)
 return t
}
let attempts=0,visited=0,prices=0,moduli=0
const solutions=[]
for(let q=15;q<4096;q+=30){
 const units=[],w=new Int32Array(q),inv=new Int32Array(q),short=new Array(q)
 for(let i=1;i*2<q;i++)if(gcd(i,q)===1){
  w[i]=up(M,i)+up(5*M*i,2*q*q)
  units.push(i)
  let n=1
  while((n*i)%q!==1)n++
  check(n<q)
  inv[i]=n
 }
 const b=Math.floor(M/(3*q))
 function weight(x,y){let m=inv[x]*y%q;return w[Math.min(m,q-m)]}
 function potential(x,current,h,left){
  if(current>=M)return true
  if(!h||!left)return false
  if(short[x]===undefined){
   let xs=[]
   for(let y of units){
    if(y>=x)break
    let val=weight(x,y)
    if(val>b*y)xs.push([val,y])
   }
   short[x]=xs
  }
  let list=short[x],t=current+b*left
  for(let [price,y] of list){
   if(y>h)break
   t+=price-b*y
  }
  if(t<M)return false
  for(let [price,y] of list){
   if(y>h)break
   prices++
   let s=current*y+left*price
   for(let [v,z]of list){
    if(z>h)break
    s+=Math.max(0,v*y-price*z)
   }
   check(Number.isSafeInteger(s))
   if(s<M*y)return false
  }
  return true
 }
 function walk(prefix,score,limit,money){
  visited++
  if(prefix.length>=3&&score.every(v=>v>=M))solutions.push([q,[...prefix].reverse()])
  for(let t=limit-1;t>=0;t--){
   let x=units[t]
   if(x>money)continue
   let boundary=false
   for(let i=0;i<prefix.length;i++)if(!potential(prefix[i],score[i],x,money)){boundary=true;break}
   if(boundary)break
   attempts++
   let fixed=0
   for(let y of prefix)fixed+=weight(x,y)
   if(!potential(x,fixed,x-1,money-x))continue
   let next=score.map((a,i)=>a+weight(prefix[i],x))
   next.push(fixed)
   walk(prefix.concat([x]),next,t,money-x)
  }
 }
 walk([],[],units.length,q)
 moduli++
}
check(moduli===137)
const expected=[4,8,12].map(k=>[2**k-1,[...Array.from({length:k-1},(_,i)=>2**i),2**(k-1)-1]])
check.deepEqual(solutions,expected)
console.log(JSON.stringify({moduli,visited,attempts,prices,solutions}))
