"use strict"
const R=n=>Array.from({length:n},(_,i)=>i)
const ok=x=>{if(!x)throw Error("failed")}
function proj(a,i){return i+"|"+a.filter((_,j)=>i!==j).join(":")}
function check(A){
  let sums=new Map(),piv=new Map(),rows=new Map()
  for(let [a,s] of A){
    let v=new Set()
    for(let j of R(a.length)){
      let p=proj(a,j)
      if(!rows.has(p))rows.set(p,rows.size)
      sums.set(p,(sums.get(p)||0)+s)
      v.add(rows.get(p))
    }
    while(v.size){
      let n=Math.max(...v)
      if(!piv.has(n)){piv.set(n,v);break}
      for(let j of piv.get(n))if(v.has(j))v.delete(j);else v.add(j)
    }
  }
  ok([...sums.values()].every(x=>x===0)&&piv.size===A.length-1)
  return piv.size
}

function entry(x,y,z){
  if(x===2)return -entry(0,y,z)-entry(1,y,z)
  if(y===2)return -entry(x,0,z)-entry(x,1,z)
  if(z===2)return -entry(x,y,0)-entry(x,y,1)
  return [0,0,-1,1,-1,1,1,0][4*x+2*y+z]
}
let H=[]
for(let x=0;x<3;x++)for(let y=0;y<3;y++)for(let z=0;z<3;z++){
  const v=entry(x,y,z)
  if(v)H.push([[x,y,z],v])
}
ok(entry(2,2,1)===2)
console.log(H.length,check(H),entry(2,2,1))
