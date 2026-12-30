"use strict";
// Independent finite checks for PC-ESP-01-A089 and PC-ESP-01-A291.
// Run with Node.js 20 or newer. No packages, files or network are used.
// This independent test supplements the research archive.
// Matching computations do not certify the analytic arguments.
const assert = require("node:assert/strict");

// For each small Schur instance branch on the first freely colorable integer.
// At each insertion keep a new table of bit sets indexed by the numbers
// of distinct values and extra copies. Table entries encode reachable sums.
function early(){
const result=[]
for(let s=3;s<=7;s++)for(let k=s+(s>4);k<[9,10,11,12,14][s-3];k++){
 const n=k*(k+s*(s-1)/2)+k+s*(s-2),m=k-s
 const allowed=(2n<<BigInt(n))-2n
 let nodes=0
 function include(table,y){
   const next=table.slice()
   for(let used=1;used<=s;used++)for(let extra=0;extra<=m;extra++){
     const dest=used*(m+1)+extra
     let value=next[dest]
     for(let copies=1;copies<=extra+1;copies++)value|=table[dest-m-copies]<<BigInt(y*copies)
     next[dest]=value&allowed
   }
   return next
 }
 function least(set){return (set&-set).toString(2).length-1}
 function walk(r,b,red,blue){
  nodes++
  while(true){
   const banR=red.at(-1),banB=blue.at(-1)
   if((banR&r)|(banB&b)|(banR&banB))return
   const free=allowed^(r|b)
   if(!free)throw Error('Avoiding coloring found.')
   let fr=banB&free,fb=banR&free
   if(!(fr|fb)){
     let y=least(free),p=1n<<BigInt(y)
     walk(r|p,b,include(red,y),blue)
     walk(r,b|p,red,include(blue,y))
     return
   }
   r|=fr;b|=fb
   while(fr){red=include(red,least(fr));fr &=fr-1n}
   while(fb){blue=include(blue,least(fb));fb &=fb-1n}
  }
 }
 const zero=Array((s+1)*(m+1)).fill(0n);zero[0]=1n
 walk(2n,0n,include(zero,1),zero)
 result.push([s,k,n,nodes])
}
return [result.length,result.reduce((m,t)=>m+t[3],0),result]
}

// For a fixed s the derivative argument is checked in the text of A089.
// Find the first admissible k by direct maximization over b, then test
// both direct bounds and the available distance certificates for each b.
// All integer products are exact in this finite range. Quotient denominators
// are at most 4000, far below the reciprocal of the rounding error.
function analyze(){
const T=x=>x*(x-1)/2;let nums=[0,0,0,0,0,0],examples={},left=[];
for(let s=8;s<=500;s++){let h=false
 for(let k=s+1;k<2*s;k++){
 let t=k+T(s),N=k*t+k+s*(s-2),d=k-s,Db=b=>T(b+1)+d+(s-b)*(t+k*b)+T(s-b);
 if(!h){if(Math.max(...Array.from({length:s-1},(_,j)=>Db(1+j)))>N)continue;h=true;if([18,19,50,100].includes(s))examples[s]=k}
 nums[0]++
 for(let b=1;b<s;b++){
 nums[1]++;let a=s+b,m=s-b,L=t+k*b,F=Db(b)+L+a-2-N;
 if((m+1)*L+k*a<=N || (m*b>=d-1&&F<=0)){nums[2]++;continue}
 let ok=false;if(b*(m-1)>=d)for(let e=1;e<m&&b*(m-e)>=d-1;e++){
 let R=Math.ceil(s/2)+e+2+Math.ceil((2*e+1)/(s-3));
 if(N-L-2*a+m+2>=k*(a+1+R)&&Math.floor((N-k*a)/(m+1))>=Math.ceil(N/k)+R&&L-Math.ceil(F/e)>=Math.ceil(N/k)+R){ok=true;break}
 if(L-Math.ceil(F/m)<Math.ceil(N/k)+R|| Math.floor((N-k*a)/(m+1))<Math.ceil(N/k)+R||N-L-2*a+m+2<k*(a+1+R))break
 }
 if(ok){nums[3]++;continue}
 nums[4]++;if(left.length<50)left.push([s,k,b])
 let z=1;for(let i=1;i<=b;i++)z=z*(a-i)/i;nums[5]+=z
 }
 }
}return {nums,examples,left}
}

// Only the reported residual triples need a complete enumeration of the
// actual blue subsets. Use the first s red points in the initial segment.
function calc(){
let total=[0,0,0];
for(let s=8;s<=18;s++)for(let b=1;b<=3;b++){
let k=s+1,a=s+b,m=s-b,N=k*(k+s*(s-1)/2)+k+s*(s-2)
function subsets(A=[],h=1){if(A.length<b){
for(let j=h;j<=a-b+A.length;j++)subsets([...A,j],j+1);return}
let red=Array.from({length:a},(_,i)=>i+1).filter(i=>!A.includes(i)), sum=u=>u.reduce((u,v)=>u+v,0),U=sum(red),c=red.map(i=>U+i)
if(A[0]+sum(A)+sum(c.slice(0,m))>N)throw Error();let W=A[0]+sum(A)+sum(c.slice(0,m))
for(let [j,y] of red.entries()){
 if(!red.slice(1).some(x=>red.some(z=>A.includes(x+y-z))))continue;
 let base=c.filter(a=>a!==c[j]).slice(0,m-1), high=2*c[j]+sum(A)+sum(base)
 if(high<=N){total[0]++;return}
 for(let e=1;e<m;e++){let R=Math.ceil(s/2)+e+2+Math.ceil((2*e+1)/(s-3)), X=Math.min(c[0]-1,Math.floor((N-high+sum(base.slice(-e)))/e))
 if(k*(a+1+R)<=W&&W<=k*(X-R)){total[1]++;return}}
}total[2]++
}subsets()
}return total}

// In A291 represent an endpoint p as an integer in units of 1/200.
// Use a digamma recurrence to p+512 and the lower bound log(p+511.5).
// The atanh series rounds all positive terms down. Each reciprocal that
// is subtracted rounds up. A negative bracket takes the upper weight.
// For k > 215, (p+k+0.5)/x exceeds two, so all omitted terms are positive.
function shapeBound(){
const B=10n**30n
function logBound(n,d){
 if(n<d)throw Error('log below one')
 if(n>2n*d)return logBound(n,2n*d)+logBound(2n,1n)
 let x=B*(n-d)/(n+d),y=x,acc=0n
 for(let j=1n;j<69n;j+=2n){acc+=2n*y/j;y=y*x*x/(B*B)}
 return acc
}
let worst=B,grid=null,ct=0
for(let p=2n;p<=20000n;p+=(p<200n?2n:10n)){
 let l=p-(p<=200n?2n:10n),x=l+125n
 let psi=logBound(p+200n*512n-100n,x)
 for(let h=2n;h<512n;h++)psi-=(B*200n+p+h*200n-1n)/(p+h*200n)
 let lo=B,hi=B,S=0n
 for(let k=1n;k<=215n;k++){
  let den=p+200n*k
  lo=lo*x/den;hi=(hi*x+den-1n)/den
  let factor=k*psi-B
  S+=factor*(factor<0?hi:lo)
  psi+=200n*B/(den+200n)
 }
 let bound=S/B-B/2n
 if(bound<=0n)throw Error(String(p)+' '+bound)
 if(bound<worst){worst=bound;grid=[Number(l)/200,Number(p)/200]}
 ct++
}
return [ct,grid,String(worst)]
}

const [cases,nodes,detail] = early();
assert.deepEqual([cases,nodes],[28,27182]);
console.log("A089 small cases and closed nodes", cases,nodes);
for (const [s,k,n,count] of detail) console.log("s k N nodes",s,k,n,count);
const middle=analyze();
assert.deepEqual(middle.nums,[100749,33416790,33392606,24151,33,6974]);
const residual=[];
for (let s=8;s<=18;s++) for (let b=1;b<=3;b++) residual.push([s,s+1,b]);
assert.deepEqual(middle.left,residual);
console.log("A089 pairs, triples, direct, distance, residual, prefixes",...middle.nums);
const prefixes=calc();
assert.deepEqual(prefixes,[6464,510,0]);
console.log("A089 prefix direct, distance, untreated",...prefixes);
const [count, interval, units]=shapeBound();
assert.equal(count,2080);
assert.deepEqual(interval,[99.95,100]);
assert.ok(BigInt(units)>10n**26n);
console.log("A291 intervals and least margin interval",count,interval);
console.log("A291 lower margin in units of 10^-30",units);
