'use strict';
// Alternative finite prefix verification for the two-color threshold problem.
// Find the maximum at the vertex of the integer quadratic. Use cross products
// for interval feasibility, then enumerate complements of prefixes that remain.
const assert=require('node:assert/strict');
const exceptional=[];
function checkSchurFormula(){
let c=n=>n*(n-1)/2
for(let s of [3,4,5,6,7,8,18,19,50,100]){
 let f=k=> {let t=k+c(s), T=k*t+k+s*(s-2),max=0
 for(let b=1;b<s;b++){
 let D=c(b+1)+k-s+(s-b)*(t+k*b)+c(s-b),a=D-T
 let prod=(s-1)*(k-1-s/2)*b-(k-1)*b*b-(k-s)*t-c(s)
 if(a!==prod)throw Error('quadratic');
 max=Math.max(max,D)
 }return [max,T]}
 let k=s+(s>=5?1:0);while(f(k)[0]>f(k)[1])k++
 console.log('Threshold',s,k)
}
let count=0,triple=0,middle=0,need=[],subsets=0
for(let s=8;s<=500;s++)for(let k=s+1;k<2*s;k++){
 let d=k-s,t=k+c(s),T=k*t+k+s*(s-2)
 let vertex=Math.max(1,Math.round((s-1)*(2*k-2-s)/(4*(k-1))))
 let N=Math.max(T,c(vertex+1)+d+(s-vertex)*(t+k*vertex)+c(s-vertex))
 count++
 for(let b=1;b<s;b++){
  let m=s-b,L=t+k*b,a=s+b,D=c(b+1)+d+m*L+c(m)
  triple++;if(D>N)throw Error("D");
  if((m+1)*L<=N-k*a)continue
  if(m*b<d-1)throw Error('mb')
  let F=D-N+L+a-2;if(F<=0)continue
  let done=false
  for(let e=1;e<m&&b*(m-e)>=d-1&&b*(m-1)>=d;e++){
    let R=Math.ceil(s/2)+e+2+Math.ceil((2*e+1)/(s-3))
    let l=R+Math.ceil(N/k)
    if(k*(a+1+R)<=N-L-2*a+m+2&&(m+1)*l<=N-k*a&&e*(L-l)>=F){done=true;break}
  }
  if(done) middle++
  else {let y=1;for(let j=1;j<=b;j++)y=y*(s-1+j)/j;subsets+=y;need.push([s,k,b,N])}
 }
}
console.log(JSON.stringify({count,triple,middle,remaining:need.length,subsets}))
 assert.deepEqual([count,triple,middle,need.length,subsets],[124729,41541659,768918,54,49169]);exceptional.push(...need)
}
function audit(){
 let total=[0,0,0],examples=[]
 for(let [s,k,b,N] of exceptional){
 let d=k-s,m=s-b,a=s+b
 function visit(B,pos){
 if(B.length<b){for(let t=pos;t<=a-b+B.length;t++)visit([...B,t],t+1);return}
 let A=Array.from({length:a},(_,j)=>j+1).filter(j=>!B.includes(j))
 let add=r=>r.reduce((o,n)=>o+n,0), C=A.map(i=>add(A)+i+(d-1)*A[0])
 let W=add(B)+d*B[0]+add(C.slice(0,m))
 if(W>N||C[0]<=a)throw Error('size')
 for(let j=0;j<s;j++){
 let v,x,z
 search:for(let w of B)for(let i of A.slice(d>1?1:0)){let p=i+A[j]-w;if(A.includes(p)){v=w;x=i;z=p;break search}}
 if(!x)continue
 let diff=A.filter(i=>i!==x).concat(Array(d-1).fill(A[0]),z)
 if(diff.length!==k-1||new Set(diff).size!==s-1||add(diff)!==C[j]-v)throw Error('diff')
 let fixed=B.concat(Array(d-1).fill(B[0]),C[j]),more=C.filter((u,i)=>i!==j).slice(0,m-1)
 for(let e=0;e<m;e++){
 let R=Math.ceil(s/2)+e+2+Math.ceil((2*e+1)/(s-3))
 let list=fixed.concat(more),H=add(list)+C[j],X=Math.min(C[0]-1,e?Math.floor((N-H)/e):0)
 if((!e&&H<=N)||(e&&k*(a+1+R)<=W&&W<=k*(X-R))){
 if(list.length!==k-e-1||new Set(list).size!==s-e||add(list)+v<=a||H+e*X>N||!list.includes(v))throw Error('not legal')
 total[0]++;total[1+Number(e>0)]++;return
 }
 more.pop()
 }
 }
 examples.push([s,k,b,B])
 }
 visit([],1)
 }
 assert.deepEqual(examples,[]);assert.deepEqual(total,[49169,48100,1069]);console.log(JSON.stringify(total))
}
checkSchurFormula();
audit();
