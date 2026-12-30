"use strict"
// A direct check verifies all returned certificates in 28 coordinates.
const assert=x=>{if(!x)throw Error("verification failed")}
function nodes8(){
let g=new Map(),a=[]
function solve(r,l){
 if(l.length){for(let x of l)solve(r.concat(x),l.filter(y=>x!==y));return}
 let index=[];r.forEach((x,i)=>index[x]=i)
 let y=(i,j)=>+(index[i]<index[j]);let b=0
 for(let i=0;i<8;i+=2)for(let j=i+2;j<8;j+=2){
   b=b*8+4*y(i+1,j)+2*(y(i,i+1)+y(i+1,j+1)-y(i,j+1))+(y(i,j)+y(j,j+1)-y(i,j+1))
 }
 if(!g.has(b))g.set(b,[])
 g.get(b).push(r.join(""))
}
solve([],[0,1,2,3,4,5,6,7]);return g}
function bitval(s){
 let y=(i,j)=>+(s.indexOf(i)<s.indexOf(j));let w=[0,2,4,6].map(i=>y(i,i+1));for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)w.push(y(2*i+1,2*j+1));return w.reduce((r,d)=>r*8+d,0)
}

function flags(s){
  let v=[]
  for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)
    v.push(+(s.indexOf(i)<s.indexOf(j)))
  return v
}
const g=nodes8(),V=new Map(),key=new Map()
for(const h of g.values())for(let a of h){
  assert([...a].sort().join("")==="01234567"&&!V.has(a))
  V.set(a,flags(a));key.set(a,bitval(a))
}
assert(V.size===40320&&g.get(0).length===16)
const hole=[]
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)hole.push((i>>1)===(j>>1)?2:[[1,3],[0,1]][i%2][j%2])
const small=[new Map([[0,[]]])]
for(let t=0;t<4;t++){
  const next=new Map()
  for(let [z,w] of small[t])for(let a of g.get(0))next.set(z+key.get(a),w.concat(a))
  small.push(next)
}
function expand(mask,n,z){
  if(z<0||n<0)return
  if(!mask)return small[n].get(z)
  if(!n)return
  let lo=mask&-mask,b=mask-lo
  for(let m=b;;m=(m-1)&b){
    for(let a of g.get(m+lo)||[]){
      let w=expand(mask-m-lo,n-1,z-key.get(a))
      if(w)return w.concat(a)
    }
    if(!m)break
  }
}
let total=0
for(let [b,h] of g)for(let v of h){
  let target=parseInt("2222111111",8)+key.get(v)
  let w
  if(b)w=expand(b,5,target)
  else for(let a of g.get(0)){
    let r=small[4].get(target-key.get(a))
    if(r){w=r.concat(a);break}
  }
  assert(w&&w.length===5)
  for(let j=0;j<28;j++)assert(w.reduce((s,a)=>s+V.get(a)[j],0)===hole[j]+V.get(v)[j])
  total++
}
assert(total===40320)
console.log("Checked",total,"height-five decompositions in 28 coordinates.")
function bitper(x){let y=[];for(let i=3;i>=0;i--)if(x>>i&1)y.push(2*i);for(let i=3;i>=0;i--)if(!(x>>i&1))y.push(2*i+1,2*i);for(let i=3;i>=0;i--)if(x>>i&1)y.push(2*i+1);return y}

const even=[0,3,5,6,9,10,12,15],lengths=[0,0,0,5,0,5,6,8]
const rows=even.map(bitper),prefix=rows.map((r,i)=>r.slice(0,lengths[i]))
for(let j=0;j<28;j++)assert(rows.reduce((s,r)=>s+V.get(r.join(""))[j],0)===2*hole[j])
const y=[1,2,2,1,2,1,2,1]
for(let i=0;i<8;i++)assert(prefix.filter(r=>r.includes(i)).length===2*y[i])
for(let x of [0,1,2,4,8,15]){
  const r=bitper(x)
  for(let k=0;k<=8;k++){
    let a=r.slice(0,k)
    if(a.includes(1))assert([3,5,7].filter(i=>a.includes(i)).length>=2)
  }
}
console.log("Nine-label prefix counts and forced-row inequalities verified.")
