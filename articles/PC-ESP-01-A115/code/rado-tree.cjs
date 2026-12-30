let V=[[0,0,0,1],[0,0,0,2],[0,0,1,-1],[0,0,1,0],[0,0,1,1],[0,0,1,2],[0,0,2,-1],[0,0,2,0],[0,0,3,-2],[0,1,0,-2],[0,1,0,-1],[0,1,0,0],[0,1,1,-2],[0,1,1,-1],[0,1,1,0],[0,1,1,1],[0,1,2,-2],[0,1,2,-1],[0,1,2,0],[0,2,-2,1],[0,2,0,-1],[0,2,1,-2],[1,-1,0,1],[1,0,-1,1],[1,0,0,0],[1,0,1,-1],[1,1,-2,1],[1,1,-1,0],[1,1,0,-1],[1,2,-3,1],[1,2,-2,0],[1,2,-1,-1],[1,2,0,-2]],P=[12,14,15,28,5,27,18,13,32,21,27,2,3,31,5,7,3,2,17,7,25,26,28,31,7,5,17,5,14,17,31,18,28,27,5,7,7,28,14,5,15,24,17,13,9,2]
const E=[],M=new Map(V.map((e,i)=>[e.toString(),i]))
V.forEach((x,i)=>V.forEach((y,j)=>{
 if(y[0])return
 const k=M.get(x.map((a,t)=>a-y[t]+(y[t+1]||0)).toString())
 if(k!=null)E.push([...new Set([i,j,k])])
}))
let ptr=0,leaves=0,depth=0
function closure(D){
  let change=true
  while(change){
    change=false
    for(let e of E)for(let c of [1,2,4]){
      let u=-1
      for(let j of e)if(D[j]!==c){
        if(u!==-1||!(D[j]&c)){u=-2;break}
        u=j
      }
      if(u===-1)return false
      if(u>=0){D[u]^=c;change=true}
    }
  }
  return true
}
function tree(D,l){
 if(!closure(D)){leaves++;depth=Math.max(depth,l);return}
 let j=P[ptr++]-1
 if(![3,5,6].includes(D[j]))throw Error("bad branch "+j)
 for(let c of [1,2,4])if(D[j]&c){let U=D.slice();U[j]=c;tree(U,l+1)}
}
let start=new Uint8Array(33).fill(7)
start[0]=1;start[3]=2
tree(start,0)
console.log({n:V.length,m:E.length,ptr,leaves,depth})
if(E.length!==144||ptr!==P.length||leaves!==47||depth!==7)throw Error("check failed")
