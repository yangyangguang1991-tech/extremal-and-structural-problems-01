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
let nodes=0
function dp(d){
 let key=String.fromCharCode(...d),prev=memo.get(key)
 if(prev)return prev
 ++nodes
 let L=100000,H=100000,p=-1,sc=[]
 for(let i=0;i<33;i++)if(qB.includes(d[i])){
    let u=d[i]&-d[i],l=d.slice(),r=d.slice()
    l[i]=u;r[i]^=u
    if(!force(l,[i]))l=null
    if(!force(r,[i]))r=null
    sc.push([i,l,r,(l?1:0)+(r?1:0)])
 }
 sc.sort((a,b)=>a[3]-b[3]||G[b[0]].length-G[a[0]].length)
 for(let [i,l,r,z] of sc){
    if(z+2>=L && (z?2:1)>=H)continue
    let [a,b]=l?dp(l):[1,0]
    if(a+(r?2:1)>=L && 1+Math.max(b,r?1:0)>=H)continue
    let [c,e]=r?dp(r):[1,0]
    if(a+c<L){L=a+c;p=i}
    H=Math.min(H,1+Math.max(b,e))
 }
 memo.set(key,[L,H,p])
 return [L,H,p]
}
function run(i=0,j=3){
 let a=new Uint8Array(33).fill(7);a[i]=1;a[j]=2
 if(!force(a,[i,j]))throw Error()
 let t=dp(a);console.log([i+1,j+1,t,nodes])
}
for(let [i,j] of E.filter(e=>e.length===2))run(i,j)
