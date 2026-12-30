function bounds(s,k,b){
 let C=s*(s-1)/2,t=k+C,T=k*t+k+s*(s-2),D=b*(b+1)/2+k-s+(s-b)*(t+k*b)+(s-b)*(s-b-1)/2
 return {T,D}
}
function checkSchur(s,k,t0,limit=1000000){
 const d=k-s,N=t0||bounds(s,k,1).T, mask=(1n<<BigInt(N+1))-2n
 let visited=0,done=false,answer=null
 function start(){let a=Array((s+1)*(d+1)).fill(0n);a[0]=1n;return [0n,a]}
 let cells=Array.from({length:N+1},(_,i)=>1n<<BigInt(i))
 function take(state,y){
  const w=state[1],b=BigInt(y)
  state[0]|=1n<<b
  for(let i=s;i>=1;i--){
   let L=b,tail=0n
   for(let j=0;j<=d;j++){
    let t=i*(d+1)+j
    tail=(tail|w[t-d-1])<<L
    w[t]|=tail&mask
   }
  }
 }
 function copy(T){return T.map(([z,w])=>[z,w.slice()])}
 function idx(b){return (b&(-b)).toString(2).length-1}
 function visit(T,next,c){
  if(++visited>limit)throw Error("limit")
  while(true){
   if(T[1-c][0]&cells[next])return
   take(T[c],next)
   if((T[c][1].at(-1)&T[c][0])||(T[c][1].at(-1)&T[1-c][1].at(-1)))return
   let free=mask^T[0][0]^T[1][0]
   if(!free){done=true;answer=T[0][0].toString(2);return}
   let red=free&T[1][1].at(-1),blue=free&T[0][1].at(-1)
   if(!(red|blue)){
    let i=idx(free)
    visit(copy(T),i,0)
    if(!done)visit(T,i,1)
    return
   }
   c=red?0:1;next=idx(red||blue)
  }
 }
 visit([start(),start()],1,0)
 return {s,k,N,visited,answer}
}
function test(v,detail='bound failed'){ if(!v)throw Error(JSON.stringify(detail)) }
function Dthreshold(s){
 let K=s<=4?s:s+1
 for(;;K++){
  let T=bounds(s,K,1).T
  if(Array.from({length:s-1},(_,j)=>bounds(s,K,1+j).D).every(d=>d<=T))return K
 }
}
function smallAudit(){
 let n=0,z=0
 for(let s=3;s<=7;++s){
  let first=[9,10,11,12,14][s-3]
  for(let k=Dthreshold(s);k<first;k++){
   let q=checkSchur(s,k);test(q.answer===null,q);n++;z+=q.visited
  }
  for(let k=first;k<=first+1;k++){
   let T=bounds(s,k,1).T
   test(6*s*s-14*s+11*k+1<=T&&2*k+s*(s-1)/2+1>=11)
   test((s-1)**2*(k-s-1)>=k-1+(s-1)*(s-2)/2)
   for(let b=1;b<s;b++){
    test((s-b+1)*(k+s*(s-1)/2+k*b)+k*(s+b)<=T)
    test((s-b+1)*(1+b)+(s+b)<=2*k+s*(s-1)/2+1)
   }
  }
 }
 console.log({small:n,nodes:z})
}
const ceildiv=(a,b)=>Math.floor((a+b-1)/b)
const radius=(s,e)=>ceildiv(s,2)+e+2+ceildiv(2*e+1,s-3)
let leaves=0,byShort=0,byDense=0
const sum=a=>a.reduce((x,y)=>x+y,0)
function inspect(s,k,b,T){
 const n=s+b,d=k-s,m=s-b
 const A=[],B=[]
 function visit(i){
  if(i===n){
   leaves++
   const cs=A.map(x=>sum(A)+(d-1)*A[0]+x)
   const W=sum(B)+d*B[0]+sum(cs.slice(0,m))
   test(W<=bounds(s,k,b).D&&W<=T&&cs[0]>n)
   for(let y=0;y<s;y++){
    if(!A.some((x,j)=>(d===1||j>0)&&A.some(z=>B.includes(x+A[y]-z))))continue
    let other=cs.filter((c,j)=>j!==y)
    for(let e=0;e<m;e++){
     const H=sum(B)+(d-1)*B[0]+2*cs[y]+sum(other.slice(0,m-e-1))
     if(e===0){
      if(H<=T){byShort++;return}
     }else{
      let X=Math.min(cs[0]-1,Math.floor((T-H)/e)),R=radius(s,e)
      if((n+1+R)*k<=W&&W<=(X-R)*k){byDense++;return}
     }
    }
   }
   if(A.every((x,j)=>x===2*j+1)){leaves--;return}
   throw Error(JSON.stringify({s,k,b,T,A,B}))
  }
 }
 // The last element n is always in A.
 function rec(i){
  if(i===n){
   if(A.length===s-1&&B.length===b){A.push(n);visit(i);A.pop()}
   return
  }
  if(A.length<s-1){A.push(i);rec(i+1);A.pop()}
  if(B.length<b){B.push(i);rec(i+1);B.pop()}
 }
 rec(1)
}
function middleAudit(){
 let rows=0,cases=0,dense=0,exceptional=[]
 for(let s=8;s<=500;s++){
  let C=s*(s-1)/2
  for(let k=s+1;k<2*s;k++){
   let largest=0; for(let j=1;j<s;j++)largest=Math.max(largest,bounds(s,k,j).D)
   rows++
   let T=Math.max(largest,bounds(s,k,1).T),d=k-s
   test(6*s*s-14*s+11*k+1<=T)
   for(let b=1;b<s;b++){
    cases++
    let m=s-b,A=s+b,L=k+C+k*b,D=bounds(s,k,b).D
    test(D<=T)
    if((m+1)*L+k*A<=T)continue
    test(m*b>=d-1)
    let F=D+L+A-2-T
    if(F<=0)continue
    let good=false
    for(let e=1;e<m&&b*(m-e)>=d-1;e++){
     const X=Math.min(Math.floor((T-k*A)/(m+1)),L-ceildiv(F,e)),R=radius(s,e)
     if(T-L-2*A+m+2>=(A+1+R)*k&&T<=(X-R)*k){good=true;break}
    }
    if(good){test(b*(m-1)>=d);dense++}
    else{exceptional.push([s,k,b]);inspect(s,k,b,T)}
   }
  }
 }
 console.log({rows,cases,dense,exceptional:exceptional.length,leaves,byShort,byDense})
}
smallAudit()
middleAudit()
