// Class 159, arXiv:2607.16020 Appendix D. Node, no dependencies.
'use strict'
const assert=require('node:assert/strict')
const ids=Array.from({length:16},(_,i)=>i)
const wt=x=>x===0?0:1+wt(x&(x-1))
const f=[0,0,0,3,0,0,1,0,0,0,0,2,0,1,3,3]
const g3=[0,2,-2,7,0,2,3,0,-2,4,0,8,6,9,11,9]
const E=ids.map(z=>Math.max(0,wt(z)-1))
const phi=ids.map(z=>Number(z!==0&&!(z&4)))
const signs=[1,-1,-1,1,1,1,1,-1,1,1,1,1]
const evenSigns=ids.slice(0,12).map(i=>i===10?-1:1)
const P=[]
// Pull X,Z back through the CNOTs in output order, then through H4.
function pauli(bit,Z){
 let x=Z?0:bit,z=Z?bit:0
 for(let t=8;t>=2;t>>=1){
   if(x&(t>>1))x^=t
   if(z&t)z^=t>>1
 }
 return [(x&14)|(z&1),(z&14)|(x&1)]
}
for(let bit=8;bit>0;bit>>=1){
 const [x,z]=pauli(bit,false),[u,v]=pauli(bit,true)
 P.push([x,z,0],[x^u,z^v,(1+2*wt(z&u))&3],[u,v,0])
}
const phase=(a,[x,z,l],j)=>(l+2*wt(z&j)+a[j]-a[j^x])&3
const re=[1,0,-1,0],im=[0,1,0,-1]
const plus=(a,d)=>a.map((x,i)=>x+d[i])
const mul=(a,t)=>a.map(x=>x*t)
function verify(a,d,s,want){
 P.forEach((p,i)=>{
   const coefficients={}
   for(const j of ids){
      const k=phase(a,p,j),m=d[j]-d[j^p[0]]
      const b=coefficients[m]??=[0,0]
      b[0]+=s[i]*re[k]
      b[1]+=s[i]*im[k]
   }
   for(const m in coefficients)if(coefficients[m].every(x=>!x))delete coefficients[m]
   assert.deepEqual(coefficients,want)
 })
 return plus(a,d).map(x=>x&3)
}
function direction(c,e,m,d){
 let a=(c+e-2*m+3*d)/2,b=(d-c-e)/2
 return [0,d,a,a,0,d,b,b,c,e,0,d,m,m,d,0]
}
const D=direction(1,0,1,1),H=direction(-1,2,3,1),L=direction(-1,2,-1,1)
assert.deepEqual(plus(mul(f,3),mul(H,2)),g3)
verify(f,D,signs,{1:[3,0],'-1':[3,0]})
for(const d of [H,L])verify(f,d,signs,{1:[2,0],'-1':[2,0],3:[1,0],'-3':[1,0]})
const end=verify(E,phi,evenSigns,{1:[1,0],'-1':[1,0]})
let cur=verify(f,mul(D,-1),signs,{1:[3,0],'-1':[3,0]})
for(const W of [
 [0,0,0,2,2,0,0,0,2,0,0,0,0,0,0,2],
 [0,-2,-2,-2,-2,-2,0,2,0,2,-2,-2,-2,-2,0,-2]
])cur=verify(cur,W,signs,{})
assert.deepEqual(cur,end)
// Signed Jacobian, omitting the 0-th column and the factor pi/32.
const Q=P.map((p,i)=>ids.slice(1).map(k=>signs[i]*ids.reduce((a,j)=>a-
 im[phase(f,p,j)]*(Number(j===k)-Number((j^p[0])===k)),0)))
const V=Q.slice(1).map(row=>row.map((v,j)=>v-Q[0][j]))
for(let j=0;j<4;j++){
 const d=direction(...[0,1,2,3].map(k=>j===k?2:0))
 for(const row of Q)assert.equal(row.reduce((s,v,n)=>s+v*d[n+1],0),0)
}
function rank(A){
 const p=1009
 let r=0
 A=A.map(row=>row.map(x=>(x+p)%p))
 for(let j=0;j<15;j++){
   const k=A.findIndex((v,i)=>i>=r&&v[j]!==0)
   if(k===-1)continue
   ;[A[k],A[r]]=[A[r],A[k]]
   for(let i=r+1;i<A.length;i++){
     const a=A[i][j],b=A[r][j]
     A[i]=A[i].map((x,h)=>(x*b-a*A[r][h]+p*p)%p)
   }
   r++
 }
 return r
}
assert.equal(rank(V),11)
console.log('Rank 11. All three lines, original even line and both zero-marginal segments verified.')
