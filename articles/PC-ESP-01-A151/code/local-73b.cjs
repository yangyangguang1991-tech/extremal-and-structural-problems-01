function powerFits(a,k,L){
  // Exact capped comparison, including powers much larger than the bound.
  let r=1
  for(let s=0;s<k;s++){
    if(r>Math.floor(L/a))return false
    r*=a
  }
  return r<=L
}
function prime(p){
 for(let j=2;j*j<=p;j++)if(p%j===0)return false
 return true
}
function test(p){
 const arr=Array.from({length:p},(_,i)=>i)
 let seen=new Set()
 const add=t=>{if(t%p)seen.add((p+t%p)%p)}
 if(p<=13){
  let M=new Map()
  function walk(a,start){
   if(a.length===7){
    let key=a.slice(1,-1).join(','),s=M.get(key)||[]
    for(let b of s){add(b-a[0]);add(a[0]-b)}
    s.push(a[0]);M.set(key,s);return
   }
   for(let t=start;t<p;t++){
    let b=[0,...a]
    for(let j=0;j<a.length;j++)b[j]=(b[j]+p*p-a[j]*t)%p
    walk(b,t)
   }
  }
  walk([1],0)
  return [...seen].sort((a,b)=>a-b)
 }
 function family(S){
  for(let a of S)for(let b of S)add(a-b)
 }
 if(p%6===1){
  family(new Set(arr.map(x=>(x*x*x%p)**2%p)))
 }
 if(seen.size===p-1)return
 const H=new Set(arr.slice(1).map(x=>(x*x*x%p)**2%p))
 function scale(d){
  if(d%p&&!seen.has((d+p)%p))for(let t of H){add(d*t);add(-d*t)}
 }
 if(p===37){
  function poly(X){
   let f=[1]
   for(let x of X){
    let b=[0,...f]
    for(let j=0;j<f.length;j++)b[j]=(b[j]+p*p-f[j]*x)%p
    f=b
   }
   return f
  }
  let f=poly([0,5,12,16,20,21]),g=poly([1,1,24,25,29,31])
  if(f.slice(1).join()!=g.slice(1).join())throw '37'
  scale(f[0]-g[0])
 }
 const M=arr.map(()=>new Set())
 for(let a of arr)for(let b of arr){
  let s=(a*a+a*b+b*b)%p,v=(a*b%p*(a+b)%p)**2%p
  if(M[s].has(v))continue
  for(let w of M[s])scale(v-w)
  M[s].add(v)
  if(seen.size===p-1)return
 }
 if(seen.size!==p-1)throw p
}
let count=0
for(let p=7;p<=1024;p++)if(prime(p)){
 let x=test(p);if(x)show([p,x])
 count++
}
show(count)
function divisors(M){
 let a=[]
 for(let j=1;j*j<=M;j++)if(M%j===0){a.push(j);if(j*j<M)a.push(M/j)}
 return a.sort((x,y)=>x-y)
}
function solve6(M){
 let D=divisors(M),rows=0,ans=[]
 function check(Y){
  rows++
  let G=[1n]
  for(let y of Y) G=Array.from({length:G.length+1},(_,i)=>(G[i-1]||0n)-BigInt(y)*(G[i]||0n))
  G[0]-=BigInt(M)
  let X=[0]
  G.shift()
  for(let d of D){
   let x=Y[0]+d
   if(x<=Y[1]||x>=Y[2]&&x<=Y[3]||x>=Y[4]&&x<=Y[5])continue
   while(G.length>1){
    if(G[0]%BigInt(x))break
    let A=G.slice()
    for(let i=A.length-2;i>=0;i--)A[i]+=A[i+1]*BigInt(x)
    if(A[0]!==0n)break
    G=A.slice(1)
    X.push(x)
   }
   if(X.length===6){ans.push([X,Y]);break}
  }
 }
 function rec(Y,M,start){
  if(Y.length===5){check(Y.concat(M));return}
  for(let i=start;i<D.length&&powerFits(D[i],6-Y.length,M);i++)if(M%D[i]===0)rec(Y.concat(D[i]),M/D[i],i)
 }
 rec([],M,0)
 return {rows,ans}
}
for(let m=1;m<=14;m++){
 if(![0,2,5].includes(m%7)||![0,1,2,6,7,11,12].includes(m%13))continue
 let a=solve6(7200*m)
 show([m,a.rows,a.ans])
}

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
