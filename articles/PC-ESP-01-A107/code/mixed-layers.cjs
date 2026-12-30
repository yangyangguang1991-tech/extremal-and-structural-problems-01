"use strict"
const ok=b=>{if(!b)throw Error("check failed")}
const R=n=>Array.from({length:n},(_,i)=>i)
const p=x=>(x^(x>>2))&3
const wt=x=>x.toString(2).split("1").length-1
const match=[]
for(let z of [3,6,9,12])for(let t of R(16))if(!(z&t)){
  let H=[]
  for(let h of R(16))if((z&h)===h){
    let x=t^h;H[p(x)]=[x,x^z]
  }
  for(let i of R(4))for(let j of R(4))
    ok((wt(H[i][0]^H[j][1])===2)===(i===j))
  match.push(H)
}
ok(match.length===16)
const words=["0000","1000","1100","0110","1011","0001"]
const alpha=[-2,2,-1,1,-1,1]
for(let G of [1,2]){
  let layers=[],edges=new Map(),total=[],N=0
  const edgeId=(a,b)=>{
    let key=a+"|"+b
    if(!edges.has(key)){edges.set(key,edges.size);total.push(0)}
    return edges.get(key)
  }
  for(let k of R(G))for(let u of R(6)){
    let row=new Set(),col=new Set(),E=[],mu=alpha[u]*(-2)**k
    N+=Math.abs(mu)
    for(let i of R(6)){
      let f=0,x,y,b
      if(i<4){
        [x,y]=match[k][i];b=Number(words[u][i])
      }else{
        f=i-3
        let h=k%2===i-4?k:k+1
        x=h%16;y=Math.floor(h/16)
        b=Number(h>0&&h<G&&u===(h===k?5:1))
      }
      let a="A"+i,z="A"+((i+1)%6),mid="M"+[f,y,b]
      let s="S"+[f,x,b],t="T"+[f,x,b]
      row.add(a);row.add(mid);col.add(s);col.add(t)
      for(let [l,r,w] of [[a,s,1],[mid,s,-1],[mid,t,1],[z,t,-1]]){
        let id=edgeId(l,r);total[id]+=mu*w
        E.push([id,Math.sign(mu)*w])
      }
    }
    ok(row.size===12&&col.size===12)
    layers.push({row,col,E,b:Math.abs(mu)})
  }
  ok(N===8*(2**G-1)&&total.every(v=>v===0))
  let piv=new Map()
  for(let {row,col,E} of layers){
    let h=0
    for(let a of row)for(let b of col)if(edges.has(a+"|"+b))h++
    ok(h===24&&new Set(E.map(e=>e[0])).size===24)
    let v=0n
    for(let [j] of E)v^=1n<<BigInt(j)
    while(v){
      let m=v&(-v)
      if(!piv.has(m)){piv.set(m,v);break}
      v^=piv.get(m)
    }
  }
  ok(piv.size===layers.length-1)
  for(let h=layers.length;h<=N;h++){
    let extra=h-layers.length,parts=layers.map(({b})=>{
      const v=Math.min(extra,b-1)
      extra-=v
      return [b-v,...Array(v).fill(1)]
    })
    ok(extra===0&&parts.flat().length===h)
    let acc=R(edges.size).map(()=>0),solutions=0n
    const ways=parts.map(part=>part.reduce((p,b)=>{
      let c=Array(p.length+b).fill(0n)
      for(let j=0;j<p.length;j++)for(let s=0;s<=b;s++)c[j+s]+=p[j]
      return c
    },[1n]))
    function count(i,num){
      if(i===layers.length){if(acc.every(x=>x===0))solutions+=num;return}
      const {E,b}=layers[i]
      for(let k=0;k<=b;k++){
        count(i+1,num*ways[i][k])
        if(k!==b)for(let [j,y] of E)acc[j]+=y
      }
      for(let [j,y] of E)acc[j]-=b*y
    }
    count(0,1n)
    ok(solutions===2n)
    console.log(G,h,parts.flat().reduce((a,b)=>a*BigInt(1+b),1n).toString(),solutions.toString())
  }
}
