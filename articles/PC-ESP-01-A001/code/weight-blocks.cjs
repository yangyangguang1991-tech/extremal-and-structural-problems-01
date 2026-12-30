// No dependencies. The finite-field routines here cover prime fields and F_4.
// Run with node. Small tests shorten the list of leading blocks to test the tail.
const assert=(x,msg="failed")=>{if(!x)throw Error(msg)}
function test(q,dims,split){
 const add=(x,y)=>q===4?x^y:(x+y)%q
 const mul=(x,y)=>q===4?[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]][x][y]:x*y%q
 function ratio(x,y){for(let i=1;i<q;i++)if(mul(i,y)===x)return i;throw Error("ratio")}
 const first=a=>a.find(Boolean)||0
 const norm=a=>first(a)?a.map(x=>mul(x,ratio(1,first(a)))):a
 const dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),0)
 const points=d=>Array.from({length:q**d},(_,n)=>Array.from({length:d},(_,i)=>Math.floor(n/q**i)%q)).filter(x=>first(x)===1)
 let k=0
 const blocks=dims.map(d=>Array.from({length:d},()=>k++))
 const tail=blocks.slice(split).flat(),groups=[...blocks.slice(0,split),tail]
 const data=[]
 let size=0n,weight=1n
 function append(I,R,f){
  const d=I.length,P=points(d),F=P.map(f),D=q**(d-1)
  assert(F.every(t=>Number.isInteger(t)&&t>0&&t<R)&&R%q===1)
  const S=F.reduce((a,b)=>a+b,0),c=(R-(q-1)*S%R)%R,C=(q-1)*S+c
  const Z=P.map(u=>c+q*P.reduce((a,v,j)=>a+(dot(u,v)?F[j]:0),0))
  const len=Z.reduce((a,b)=>a+b,0)
  assert(len===q**d*S+c*P.length&&len<=2*R*q**(2*d))
  size+=weight*BigInt(len)
  const M=new Map()
  P.forEach((a,i)=>{
   const W=Z.reduce((n,z,j)=>n+(dot(a,P[j])?z:0),0)
   assert(W===D*(F[i]+C),"weight identity")
   M.set(a.join(','),W)
  })
  let inv=1;while(inv<R&&D*inv%R!==1)inv++
  assert(inv<R)
  data.push({I,M,R,f,weight,C,D,inv})
  weight*=BigInt(R)
 }
 const t=dims.length-split
 append(tail,1+q*Math.ceil((q-1)**t/q),a=>{
  let o=0,z=0
  for(let d of dims.slice(split)){
   let x=first(a.slice(o,o+d));o+=d
   z=z*(q-1)+(x?ratio(x,first(a))-1:0)
  }
  return z+1
 })
 groups.forEach((G,i)=>groups.slice(i+1).forEach(H=>append([...G,...H],q+1,a=>{
  let x=first(a.slice(0,G.length)),y=first(a.slice(G.length))
  return x&&y?1+ratio(x,y):1
 })))
 blocks.forEach(I=>{
  let P=points(I.length),map=new Map(P.map((x,i)=>[x.join(','),i+1]))
  append(I,P.length+q,v=>map.get(norm(v).join(',')))
 })
 const seen=new Set()
 for(const x of points(k)){
  let total=0n,labels=[]
  for(let {I,M,f,weight} of data){
   let a=I.map(i=>x[i]),v=norm(a),W=first(a)?M.get(v.join(',')):0
   total+=weight*BigInt(W);labels.push(first(a)?f(v):0)
  }
  assert(total>0n&&total<=size&&!seen.has(total),"collision");seen.add(total)
  for(let {R,D,C,inv} of data){
   const a=Number(total%BigInt(R))*inv%R
   assert(a===labels.shift(),"digit")
   total-=BigInt(a?D*(a+C):0)
   assert(total>=0n&&total%BigInt(R)===0n)
   total/=BigInt(R)
  }
  assert(total===0n)
 }
 assert(seen.size===(q**k-1)/(q-1))
 console.log([q,dims.join('+'),split,seen.size,size.toString()])
}
for(const p of [[3,[2,1,2,1],2],[3,[1,1,1,1,1,1,1,1,1],8],[3,[2,1,1,1,1,1,1,1],5],[4,[1,2,1,1],2],[4,[1,1,1,1,1,1],3],[5,[2,1,1,1],2],[7,[1,1,1,1],2]])test(...p)

