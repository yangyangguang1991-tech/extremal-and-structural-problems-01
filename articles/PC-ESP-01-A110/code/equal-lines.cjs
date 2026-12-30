"use strict"
const R=n=>Array.from({length:n},(_,i)=>i)
const ok=x=>{if(!x)throw Error("failed")}
const v=(a,b)=>9*(a%9)+(b%9)
const U=(a,b)=>[v(a,b),v(a+1,b),v(a,b+1)]
const V=(a,b)=>[v(a+1,b),v(a,b+1),v(a+1,b+1)]
const color=p=>(Math.floor(p/9)+2*(p%9))%3
let H=[]
for(let h of R(2)){
  let special=new Set(h?U(0,4):[...V(0,0),...V(4,0)])
  function add(F,x){
    H.push([F.sort((a,b)=>color(a)-color(b)).map(p=>special.has(p)?"s":h+"_"+p),x])
  }
  for(let a of R(9))for(let b of R(9)){
    if(!(h===1&&a===0&&b===4))add(U(a,b),2**h)
    if(!(h===0&&b===0&&(a===0||a===4)))add(V(a,b),-(2**h))
  }
}
let sel=[H.findIndex(z=>z[1]===1),H.findIndex(z=>z[1]===2),3,5,9]
ok(new Set(sel).size===5)
function proj(a,i){return i+"|"+a.filter((_,j)=>i!==j).join(":")}
function box(z,x){
  let [a,s]=z
  return R(8).slice(1).map(mask=>[a.map((b,j)=>mask>>j&1?x[j]:b),
     s*(-1)**(1+R(3).reduce((m,j)=>m+(mask>>j&1),0))])
}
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
console.log("base",H.length,check(H))
for(let T of [1,2,4,7]){
  let A=[],layers=[],global=new Map(),degree=0
  for(let k=0;k<T;k++)for(let e of R(8)){
    let E=R(3).map(j=>e>>j&1)
    let p=E.reduce((a,b)=>a+b,0),f=(-1)**p*(-2)**k
    let L=H.filter((_,i)=>!sel.includes(i))
    for(let a of R(5)){
      let key
      if(a<2){
        let h=k+a
        key=E.map(y=>"B"+(h%2)+"_"+((h===0||h===T||!y)?"*":h))
      }else key=R(3).map(j=>"M"+a+"_"+k+"_"+E.filter((_,i)=>i!==a-2).join(""))
      L.push(...box(H[sel[a]],key))
    }
    let P=new Set()
    for(let [x,s] of L){
      global.set(x.join(":"),x)
      for(let j of R(3))P.add(proj(x,j))
      A.push([[...x,layers.length],s*f])
      if(s*f>0)degree+=s*f
    }
    layers.push([P,L.length])
  }
  for(let [P,n] of layers)
    ok([...global.values()].filter(x=>R(3).every(j=>P.has(proj(x,j)))).length===n)
  console.log(T,A.length,global.size,check(A),degree)
}
