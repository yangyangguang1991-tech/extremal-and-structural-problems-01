// Independent GF(4^3)=F4[U]/(U^3+ω), with ω²=ω+1.
const times=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
const field=Array.from({length:64},(_,i)=>i)
function mult(i,j){
  let t=0
  for(let u=0;u<3;u++)for(let v=0;v<3;v++){
    let k=times[(i>>(2*u))&3][(j>>(2*v))&3]
    if(u+v>=3)k=times[k][2]
    t^=k<<(2*((u+v)%3))
  }
  return t
}
const cube=x=>mult(mult(x,x),x)
const vectors=field.flatMap(i=>field.filter(j=>(i||j)&&(mult(i,i)^mult(i,j)^mult(2,mult(j,j)))<16).map(j=>[i,j]))
const C=Array.from(new Set(vectors.map(([i,j])=>[cube(i),...field.map(x=>cube(mult(i,x)^j))].join('.')))).map(w=>w.split('.'))
let words=new Map()
for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++){
  const E=C[i].map((a,k)=>a===C[j][k]?k:-1).filter(x=>x>=0)
  if(E.length>3)throw Error("wrong")
  if(E.length===3)words.set(E.join(','),(words.get(E.join(','))||0)+1)
}
if(vectors.length!==975||C.length!==325||words.size!==43680||Array.from(words.values()).filter(x=>x===5).length!==2080)throw Error('independent check failed')
console.log([vectors.length,C.length,words.size,Array.from(words.values()).filter(x=>x===5).length])
