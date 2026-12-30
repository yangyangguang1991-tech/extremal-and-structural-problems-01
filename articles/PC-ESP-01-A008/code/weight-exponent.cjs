// Prime field test of the integer block construction. Requires only Node.js.
function projective(q,d){
 const points=[]
 for(let n=1;n<q**d;n++){
  const v=Array.from({length:d},(_,i)=>Math.floor(n/q**i)%q)
  if(v.find(x=>x)!==1) continue
  points.push(v)
 }
 return points
}
function dot(x,y,q){return x.reduce((a,v,i)=>a+v*y[i],0)%q}
function ratio(x,y,q){
 if(!x||!y)return 0
 for(let j=1;j<q;j++)if((y*j)%q===x)return j-1
 throw Error("field")
}
function test(q,k,b){
 const m=Math.ceil(k/b),D=BigInt(q)**BigInt(2*b-1),blocks=Array.from({length:m},(_,i)=>Array.from({length:Math.min(k-i*b,b)},(_,j)=>i*b+j))
 const cols=[]
 let w=2n**BigInt(m)
 function add(I,func,base,mask){
  let P=projective(q,I.length)
  let scale=D/(BigInt(q)**BigInt(I.length-1))
  for(let p of P){
   let z=mask!==null?2n**BigInt(mask):w*BigInt(q)*BigInt(P.reduce((a,r,i)=>a+(dot(p,r,q)?func(r,i):0),0))
   if(z>0n)cols.push([I,p,z*scale])
  }
  w*=BigInt(base)
 }
 blocks.forEach((I,i)=>{add(I,null,1,i);add(I,(_,j)=>j,q**I.length,null)})
 blocks.forEach((I,i)=>blocks.slice(i+1).forEach(J=>{
  add([...I,...J],v=>ratio(v.slice(0,I.length).find(Boolean),v.slice(I.length).find(Boolean),q),q,null)
 }))
 const X=projective(q,k), seen=new Set()
 for(let x of X){
  let W=0n
  for(let [I,p,z] of cols)if(dot(I.map(i=>x[i]),p,q))W+=z
  if(W===0n||seen.has(W)||W%D!==0n)throw Error("collision or divisibility failure")
  seen.add(W)
 }
 if(seen.size!==(q**k-1)/(q-1))throw Error("size")
 return [q,k,b,seen.size,cols.reduce((a,c)=>a+c[2],0n).toString()]
}
for(let c of [[2,6,2],[3,5,2],[3,6,2],[3,7,3],[5,4,2],[5,5,2],[7,4,2],[11,3,1]])console.log(test(...c))

