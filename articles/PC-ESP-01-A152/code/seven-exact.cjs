function powerFits(a,k,L){
  // Exact capped comparison, including powers much larger than the bound.
  let r=1
  for(let s=0;s<k;s++){
    if(r>Math.floor(L/a))return false
    r*=a
  }
  return r<=L
}
function rows(n,C){
 let D=[]
 for(let d=1;d*d<=C;d++)if(C%d===0){D.push(d);if(d*d<C)D.push(C/d)}
 D.sort((x,y)=>x-y)
 let Y=[],ans=[],sieve=0,counts=Array(n+1).fill(0)
 function check(){
  sieve++
  let f=[1n]
  for(let a of Y)f=Array.from({length:f.length+1},(_,i)=>(f[i-1]||0n)-BigInt(a)*(f[i]||0n))
  f.shift()
  let X=[0]
  for(let d of D){
   let x=Y[0]+d
   if(x>=Y[n-1])break
   if(Y.includes(x)||Y.filter(t=>t<x).length%2)continue
   while(f.length>1){
    if(f[0]%BigInt(x))break
    let g=f.slice()
    for(let i=g.length-2;i>=0;i--)g[i]+=BigInt(x)*g[i+1]
    if(g[0])break
    X.push(x);f=g.slice(1)
   }
   if(X.length===n){ans.push([X,[...Y]]);return}
  }
 }
 function rec(L,start,Z){
  let j=Y.length
  counts[j]++
  if(j===n-2){
    // Recover the sum of the last two factors from the second product.
    let used=new Set()
    for(let [b,q] of Z){
      let w=L+b*b-q
      if(!Number.isSafeInteger(w))throw Error('sum overflow')
      if(w%b!==0)continue
      let s=w/b
      if(s<2*D[start]+2||s>L+1)continue
      // y >= b+1, z=L/y. Enforce an integer square discriminant.
      let e=BigInt(s)*BigInt(s)-4n*BigInt(L)
      if(e<0n)continue
      let h=Math.round(Math.sqrt(Number(e)))
      while(BigInt(h)*BigInt(h)>e)h--
      while(BigInt(h+1)*BigInt(h+1)<=e)h++
      if(BigInt(h)*BigInt(h)!==e||((s-h)%2))continue
      let y=(s-h)/2,z=s-y
      if(y<D[start]||z-y<2||used.has(y))continue
      if(y*z!==L||(y-b)*(z-b)!==q)throw Error("reconstruction")
      used.add(y)
      Y.push(y,z);check();Y.length=j
    }
    return
  }
  for(let i=start;i<D.length;i++){
   let a=D[i]
   if(n===j+1){if(a>L)break;if(a!==L)continue}
   if(!powerFits(a,n-j,L))break
   if(L%a)continue
   if(j!==0&&j%2===0&&a-Y[j-1]<2)continue
   let z=Z
   if(j===2){
    z=[]
    for(let d of D){
     let b=d+Y[0]
     if(b>=a)break
     if(b<=Y[1])continue
     let q=C/d
     if(q%(b-Y[1]))continue
     q/=b-Y[1]
     if(q%(a-b))continue
     q/=a-b
     if(powerFits(a-b,n-3,q))z.push([b,q])
    }
   }else if(j>2){
    z=[]
    for(let [b,q] of Z){
     if(q%(a-b))continue
     let u=q/(a-b)
     if(j===n-1?u===1:powerFits(a-b,n-j-1,u))z.push([b,u])
    }
   }
   if(!z.length)continue
   Y.push(a);rec(L/a,i,z);Y.pop()
  }
 }
 rec(C,0,[[]])
 return {C,ans,sieve,counts}
}

let tried=0,total=0
for(let m=1;m<=1547;m++){
  let z=rows(7,3326400*m)
  tried++;total+=z.sieve
  if(z.ans.length)console.log(JSON.stringify([m,z.ans]))
  if(m%100===0)console.log(m,total)
}
console.log("multipliers",tried,"factorizations passing the sieve",total)
