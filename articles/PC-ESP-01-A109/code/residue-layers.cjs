"use strict"
const R=n=>Array.from({length:n},(_,i)=>i)
const ok=x=>{if(!x)throw Error("failed")}
const v=(a,b)=>9*(a%9)+(b%9)
const U=(a,b)=>[v(a,b),v(a+1,b),v(a,b+1)]
const V=(a,b)=>[v(a+1,b),v(a,b+1),v(a+1,b+1)]
const color=p=>(Math.floor(p/9)+2*(p%9))%3
function proj(a,i){return i+"|"+a.filter((_,j)=>i!==j).join(":")}
function check(A){
  let sums=new Map(),piv=new Map(),rows=new Map()
  for(let [a,s] of A){
    let v=new Set()
    for(let j of R(a.length)){
      let p=proj(a,j)
      if(!rows.has(p))rows.set(p,rows.size)
      sums.set(p,(sums.get(p)||0n)+s)
      v.add(rows.get(p))
    }
    while(v.size){
      let n=Math.max(...v)
      if(!piv.has(n)){piv.set(n,v);break}
      for(let j of piv.get(n))if(v.has(j))v.delete(j);else v.add(j)
    }
  }
  ok([...sums.values()].every(x=>x===0n)&&piv.size===A.length-1)
  return piv.size
}
for(let t of [2,4,6,8,10,14]) {
  const N=t*(t-1),mod=[t-1,t,t+1],H=[],labs=R(3).map(()=>new Set()),all=new Set()
  for(let h=0;h<N;h++){
    const incoming=new Set(h?U(0,4):[])
    const outgoing=new Set(h<N-1?[...V(0,0),...V(4,0)]:[])
    function add(face,s) {
      const a=face.sort((x,y)=>color(x)-color(y)).map((x,j)=>{
        ok(color(x)===j)
        const name=(incoming.has(x)||outgoing.has(x)?"P":String(x))+"_"+((h+Number(outgoing.has(x)))%mod[j])
        labs[j].add(name);return name
      })
      ok(!all.has(a.join(":")));all.add(a.join(":"))
      H.push([a,BigInt(s)*(1n<<BigInt(h))])
    }
    for(const i of R(9))for(const j of R(9)){
      if(!(h>0&&i===0&&j===4))add(U(i,j),1)
      if(!(h<N-1&&j===0&&(i===0||i===4)))add(V(i,j),-1)
    }
  }
  ok(labs.every((s,i)=>s.size<=25*mod[i]+3))
  ok(H.length===159*N+3)
  console.log(t,N,...labs.map(x=>x.size),H.length,check(H),String(1n<<BigInt(N-1)))
}
