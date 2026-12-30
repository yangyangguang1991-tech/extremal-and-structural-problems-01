let V=[[0,0,0,1],[0,0,0,2],[0,0,1,-1],[0,0,1,0],[0,0,1,1],[0,0,1,2],[0,0,2,-1],[0,0,2,0],[0,0,3,-2],[0,1,0,-2],[0,1,0,-1],[0,1,0,0],[0,1,1,-2],[0,1,1,-1],[0,1,1,0],[0,1,1,1],[0,1,2,-2],[0,1,2,-1],[0,1,2,0],[0,2,-2,1],[0,2,0,-1],[0,2,1,-2],[1,-1,0,1],[1,0,-1,1],[1,0,0,0],[1,0,1,-1],[1,1,-2,1],[1,1,-1,0],[1,1,0,-1],[1,2,-3,1],[1,2,-2,0],[1,2,-1,-1],[1,2,0,-2]],P=[12,14,15,28,5,27,18,13,32,21,27,2,3,31,5,7,3,2,17,7,25,26,28,31,7,5,17,5,14,17,31,18,28,27,5,7,7,28,14,5,15,24,17,13,9,2]
const E=[],M=new Map(V.map((e,i)=>[e.toString(),i]))
V.forEach((x,i)=>V.forEach((y,j)=>{
 if(y[0])return
 const k=M.get(x.map((a,t)=>a-y[t]+(y[t+1]||0)).toString())
 if(k!=null)E.push([...new Set([i,j,k])])
}))
let G=V.map(()=>[]),memo=new Map(),qB=[3,5,6]
for(let e of E)for(let i of e)for(let j of e)if(i!==j) G[i].push(j,e.find(c=>c!==i&&c!==j)??i)
const one=d=>!(d&(d-1))
function force(d,seed) {
 for(let i of seed)for(let h=0;h<G[i].length;h+=2){
   let j=G[i][h],k=G[i][h+1],v=d[i]
   if(d[k]===v&&(d[j]&v)){
     d[j]^=v
     if(!d[j])return false
     if(one(d[j]))seed.push(j)
   }
 }
 return true
}

// Index the histogram by the maximum depth of a leaf.
const leaf=[1,[1n]]
function combine(l,r,n){
  for(let i=0;i<l.length;i++)if(l[i])for(let j=0;j<r.length;j++)if(r[j]){
    const h=1+Math.max(i,j)
    n[h]=(n[h]||0n)+l[i]*r[j]
  }
}
function best(d){
 const key=String.fromCharCode(...d)
 if(memo.has(key))return memo.get(key)
 let L=Infinity,H=[],sc=[]
 for(let i=0;i<33;i++)if(qB.includes(d[i])){
    let u=d[i]&-d[i],l=d.slice(),r=d.slice()
    l[i]=u;r[i]^=u
    if(!force(l,[i]))l=null
    if(!force(r,[i]))r=null
    sc.push([i,l,r,(l?1:0)+(r?1:0)])
 }
 sc.sort((a,b)=>a[3]-b[3]||G[b[0]].length-G[a[0]].length)
 for(let [i,l,r,z] of sc){
    if(z+2>L)continue
    let [a,b]=l?best(l):leaf
    if(!b.length||a+(r?2:1)>L)continue
    let [c,e]=r?best(r):leaf
    if(!e.length||a+c>L)continue
    if(a+c<L){L=a+c;H=[]}
    combine(b,e,H)
 }
 const result=[L,H]
 memo.set(key,result);return result
}
for(let [i,j] of [[0,3],[3,11],[11,24]]){
 let a=new Uint8Array(33).fill(7);a[i]=1;a[j]=2
 if(!force(a,[i,j]))throw Error()
 const [cost,tot]=best(a)
 console.log(i+1,j+1,cost,tot.reduce((s,n)=>s+n,0n).toString())
 tot.forEach((n,h)=>console.log(h,String(n)))
 memo.clear()
}
