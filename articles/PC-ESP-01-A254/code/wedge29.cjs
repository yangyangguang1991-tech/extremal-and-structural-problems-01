// Separate support-number check of the 29-vertex example.
// Four base coordinates and the lift coordinate. Append one fixed zero.
'use strict'
const assert=require('node:assert/strict')
const ids=n=>Array.from({length:n},(_,i)=>i)
const I=ids(6)
const B=[[-1,0,0,0,0],[1,0,0,0,1],[0,-1,0,0,0],[0,1,0,0,1],[-1,1,2,-9,0],[-2,-1,2,-1,0],[-1,1,2,1,12],[4,-4,3,1,12],[0,0,-1,0,0],[0,-1,1,0,2]]
const R=B.filter((_,i)=>i!==4).map(r=>[...r.slice(0,4),0,r[4]])
R.push([0,0,0,0,-1,0],[...B[4].slice(0,4),1,0])
const A=R.map(x=>[...x.slice(0,5),0]),b=R.map(x=>x[5])
// Integral row elimination. No floating point operations on coordinates.
function echelon(M,n){
 let B=M.map(r=>r.map(BigInt)),k=0
 for(let j=0;j<n;j++){
  let p=B.findIndex((r,i)=>i>=k&&r[j]!==0n)
  if(p<0)continue
  ;[B[p],B[k]]=[B[k],B[p]]
  for(let t=k+1;t<B.length;t++){
   if(B[t][j]===0n)continue
   let a=B[k][j],c=B[t][j]
   for(let l=j;l<B[t].length;l++)B[t][l]=a*B[t][l]-c*B[k][l]
  }
  k++
 }
 return {B,k}
}
function solve(M){
 const {B,k}=echelon(M,6)
 if(k!==6)return
 let v=I.map(()=>0n),d=1n
 for(let i=5;i>=0;i--){
   let n=d*B[i][6]
   for(let j=i+1;j<6;j++)n-=B[i][j]*v[j]
   v=v.map(x=>x*B[i][i]);d*=B[i][i];v[i]=n
 }
 if(d<0n){d=-d;v=v.map(x=>-x)}
 return {d,v}
}
let tests=0
const V=new Map,facets=ids(A.length),sum=[0,0,0,0,0,1]
function enumerate(S,j){
 if(S.length===5){
   tests++
   const sol=solve([[...sum,0],...S.map(i=>[...A[i],b[i]])])
   if(!sol)return
   const {v,d}=sol,act=[]
   for(let i of facets){
     const diff=I.reduce((t,k)=>t+BigInt(A[i][k])*v[k],-BigInt(b[i])*d)
     if(diff>0n)return
     if(diff===0n)act.push(i)
   }
   V.set(act.join('/'),act)
   return
 }
 for(let i=j;i<=A.length-(5-S.length);i++)enumerate([...S,i],i+1)
}
enumerate([],0)
assert.equal(tests,462)
const all=[...V.values()]
assert.equal(all.length,29)
// Every nonempty face is an intersection of facets. Build all such
// vertex sets, and use the rank of the common active equations.
const F=new Map,queue=[]
function add(L){
 if(!L.length)return
 let s=L.join('/')
 if(F.has(s))return
 const act=all[L[0]].filter(k=>L.every(i=>all[i].includes(k)))
 const dim=6-echelon([sum,...act.map(k=>A[k])],6).k
 F.set(s,{L,act,dim});queue.push(L)
}
add(ids(all.length))
for(const L of queue)for(let j of facets)add(L.filter(i=>all[i].includes(j)))
const faces=ids(6).map(d=>[...F.values()].filter(t=>t.dim===d))
const fv=faces.map(t=>t.length)
assert.deepEqual(fv,[29,82,90,46,11,1])
const tris=faces[2].filter(t=>t.L.length===3)
assert.equal(tris.length,24)
const hist=[0,0,0,0]
for(let T of faces[3]){
 let count=tris.filter(t=>t.L.every(i=>T.L.includes(i))).length
 assert(count<=3)
 hist[count]++
}
// Check all support-number constraints modulo a prime.
// At every nonsimple vertex enumerate all six-subsets; each gives a
// linear dependence by the signed cofactors after projection.
function det(M){
 if(M.length===0)return 1
 return M[0].reduce((s,v,j)=>v===0?s:s+v*(j%2?-1:1)*
    det(M.slice(1).map(r=>r.filter((_,k)=>k!==j))),0)
}
function choose(act,j=0,part=[]){
 if(part.length===6){
  let out=facets.map(()=>0)
  part.forEach((i,h)=>{
   out[i]=(h%2?-1:1)*det([sum,...part.filter(v=>v!==i).map(v=>A[v])])
  })
  assert(out.every(v=>Number.isSafeInteger(v)&&Math.abs(v)<1000000000))
  matrix.push(out)
  return
 }
 for(let h=j;h<act.length;h++)choose(act,h+1,[...part,act[h]])
}
const matrix=[]
for(let act of all)choose(act)
for(let r of matrix)for(let i of facets)r[i]%=1009
let k=0
const p=1009
for(let j of facets){
 let a=matrix.findIndex((r,i)=>i>=k&&r[j]%p!==0)
 if(a<0)continue
 ;[matrix[k],matrix[a]]=[matrix[a],matrix[k]]
 for(let i=k+1;i<matrix.length;i++){
   let u=matrix[k][j],v=matrix[i][j]
   matrix[i]=matrix[i].map((x,h)=>(u*x-v*matrix[k][h])%p)
 }
 k++
}
assert.equal(k,5)
console.log({tests,fv,triangles:tris.length,threeFaceHistogram:hist,supportRank:k})
