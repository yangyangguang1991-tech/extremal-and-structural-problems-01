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

let lines=[]
const w=[1,-1,1,-1,1,-2,3]
w.push(-w.reduce((a,b)=>a+b,0))
for(let c of R(3)){
  let used=new Set()
  function block(B){
    for(let s of B)used.add(s)
    ok(B.reduce((a,b)=>a+w[b],0)===0)
    for(let i of B.slice(1)){
      let j=Math.floor(lines.length/2)
      for(let h of [i,B[0]])lines.push({at:["x"+h,"y"+j],color:c,
         val:w[i]*(h===i?1:-1)})
    }
  }
  for(let i=1;i<=6;i++)if(i%3===c)block(i<5?[i,i-1]:[i,i-1,i-5])
  block([7,...R(7).filter(i=>!used.has(i))])
}
function cells(a){return [[[a.color,...a.at],a.val],[[(a.color+1)%3,...a.at],-a.val]]}
let sel=[lines.find(z=>z.color===1&&z.val===1),lines.find(z=>z.color===1&&z.val===3)]
for(let x of lines)if(!sel.includes(x)&&sel.length<4)sel.push(x)
ok(sel.every(x=>x!==undefined))
let H=lines.flatMap(cells)
console.log(H.length,check(H))
for(let T of [1,2,4,8]){
  let A=[],layers=[],global=new Map(),degree=0
  for(let k=0;k<T;k++)for(let e of R(4)){
    let E=R(2).map(j=>e>>j&1),factor=(-1)**(E[0]+E[1])*(-3)**k
    let L=lines.filter(x=>!sel.includes(x)).flatMap(cells)
    for(let a of R(4)){
      let key
      if(a<2){
        let h=k+a
        key=E.map(y=>"b"+(h%2)+"_"+((h===0||h===T||!y)?"*":h))
      }else key=E.map(()=>"m"+a+"_"+k+"_"+E[3-a])
      let z=sel[a]
      for(let mask of [1,2,3]){
        let at=z.at.map((v,i)=>mask>>i&1?key[i]:v)
        L.push(...cells({at,color:z.color,val:z.val*(mask===3?-1:1)}))
      }
    }
    let P=new Set()
    for(let [x,s] of L){
      global.set(x.join(":"),x)
      for(let j of R(3))P.add(proj(x,j))
      A.push([[...x,layers.length],s*factor])
      if(s*factor>0)degree+=s*factor
    }
    layers.push([P,L.length])
  }
  for(let [P,n] of layers)
    ok([...global.values()].filter(x=>R(3).every(j=>P.has(proj(x,j)))).length===n)
  console.log(T,A.length,global.size,check(A),degree)
}
