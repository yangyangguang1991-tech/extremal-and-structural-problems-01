"use strict"
const ok=b=>{if(!b)throw Error("check failed")}
const mod=10007, R=n=>Array.from({length:n},(_,i)=>i)
const palette=t=>t<0?[0,1,2]:[t,(t+1)%3]
function rank(A){
  let Z=new Map()
  for(let a of A){
    let s=new Map()
    for(let [i,x] of a){
      let y=((s.get(i)||0)+x+mod)%mod
      if(y)s.set(i,y);else s.delete(i)
    }
    while(s.size){
      let i=Math.max(...s.keys()),x=s.get(i)
      if(!Z.has(i)){
        let r=1;while(r*x%mod!==1)r++
        for(let [j,y] of s)s.set(j,y*r%mod)
        Z.set(i,s);break
      }
      for(let [j,y] of Z.get(i)){
        let z=((s.get(j)||0)+mod*mod-x*y)%mod
        if(z)s.set(j,z);else s.delete(j)
      }
    }
  }
  return Z.size
}
function test(L,w,q){
  let V=[],E=[],B=w.map(()=>[]),W=[]
  function node(side,t=-1){
    let a={side,t,i:V.length}
    V.push(a);return a
  }
  function edge(a,b,y){
    ok(a!==b&&a.side!==b.side)
    E.push({a,b,y})
  }
  const val=s=>s>0?w[s-1]:q-w[-s-1]
  for(let [i,j,k] of L){
    ok(val(i)+val(j)+val(k)===q)
    let G=[1,-1].map(h=>{
      let a=node(h),b=node(-h)
      edge(a,b,[val(k),val(i),val(j)])
      return [[a,0,i],[a,2,-j],[b,0,-k],[b,1,j]]
    })
    for(let r of R(4))B[Math.abs(G[0][r][2])-1].push([G[0][r],G[1][r]])
  }
  for(let i of R(w.length)){
    let a=node(1),b=node(-1),H=R(3).map(t=>[a,b,t])
    for(let pair of B[i]){
      let c=pair[0][1],r=H.findIndex(([u,v,t])=>t!==c)
      let [u,v,t]=H.splice(r,1)[0],p=node(1),m=node(-1)
      H.push([u,m,t],[p,m,3-t-c],[p,v,t])
      for(let [z,d,s] of pair)W.push([z,z.side*Math.sign(s)>0?m:p,d,s])
    }
    for(let [u,v,t] of H)W.push([u,v,t,i+1])
  }
  for(let [u,v,t,s] of W){
    let n=u.side===v.side?1:2,x=val(s)
    for(let k=0;k<=n;k++){
      let z=k===n?v:node(-u.side,t)
      let y=[0,0,0];y[t]=x;y[(t+1)%3]=q-x
      edge(u,z,y);u=z;x=q-x
    }
  }
  let check=V.map(()=>[0,0,0]),seen=new Set(),cols=[]
  for(let [j,{a,b,y}] of E.entries()){
    let key=[a.i,b.i].sort().join(",")
    ok(!seen.has(key));seen.add(key)
    ok(y.every(h=>h>=0)&&y.reduce((x,z)=>x+z,0)===q)
    for(let c of R(3)){
      check[a.i][c]+=y[c];check[b.i][c]+=y[c]
      if(palette(a.t).includes(c)&&palette(b.t).includes(c))
        cols.push([[3*a.i+c,1],[3*b.i+c,1],[3*V.length+j,1]])
    }
  }
  for(let a of V)for(let c of R(3))
    ok(check[a.i][c]===(palette(a.t).includes(c)?q:0))
  let d=cols.length-rank(cols)
  ok(d===w.length-rank(L.map(row=>row.map(j=>[Math.abs(j),Math.sign(j)]))))
  ok(V.length<=8*w.length+44*L.length)
  console.log(L.length,w.length,V.filter(z=>z.side===1).length,
    V.filter(z=>z.side===-1).length,E.length,cols.length,d)
}
test([[1,2,3]],[1,2,4],7)
test([[1,1,-2],[2,2,-3],[-3,-3,3]],[1,2,4],4)
test([[1,-1,2],[2,3,-3]],[1,0,2,3],5)
test([[1,-2,3],[-1,2,4],[3,4,-5]],[2,2,0,0,0],5)
for(let q of [7,113,1009]){
  let w=[1],L=[]
  function calc(z){
    let i=1
    for(let b of z.toString(2).slice(1)){
      let j=w.push(2*w[i-1]);L.push([i,i,-j]);i=j
      if(b==="1"){j=w.push(w[i-1]+1);L.push([i,1,-j]);i=j}
    }
    return i
  }
  let u=calc(q),v=calc(q-2);L.push([u,-u,-u])
  ok(w[v-1]===q-2)
  test(L,w,q)
}
