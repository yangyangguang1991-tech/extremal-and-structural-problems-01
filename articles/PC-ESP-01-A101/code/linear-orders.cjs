"use strict"
const ok = b => {if(!b) throw Error("check failed")}
const R = n => Array.from({length:n},(_,i)=>i)
const add = (m,k,x=1) => m.set(k,(m.get(k)||0)+x)
const edge = (u,v) => String(u<v?[u,v]:[v,u])
let N=0, V=[]
function perm(p,L){
  if(L.length){
    for(let i of L) perm([...p,i],L.filter(j=>j!==i))
    return
  }
  N++
  const y=(i,j)=>+(p.indexOf(i)<p.indexOf(j))
  for(let i=0;i<8;i+=2)for(let j=i+2;j<8;j+=2){
    if(y(i+1,j)||y(i,i+1)+y(i+1,j+1)!==y(i,j+1)||
       y(i,j)+y(j,j+1)!==y(i,j+1))return
  }
  V.push(R(8).flatMap(i=>R(8).filter(j=>j>i).map(j=>y(i,j))))
}
perm([],R(8))
let T=R(8).flatMap(i=>R(8).filter(j=>j>i).map(j=>
   (i>>1)===(j>>1)?2:[[1,3],[0,1]][i%2][j%2]))
ok(N===40320&&V.length===16)
ok(T.every((x,i)=>V.reduce((a,v)=>a+v[i],0)===4*x))
let S=new Set()
for(let a of V)for(let b of V)S.add(String(a.map((x,i)=>x+b[i])))
for(let a of V)for(let b of V)ok(!S.has(String(T.map((x,i)=>x-a[i]-b[i]))))
console.log("LO8",N,V.length,S.size)
const A=R(4).map(i=>[2*i,2*i+1])
const B=R(4).map(i=>[2*i+1,(2*i+2)%8])
const C=R(4).map(i=>[i,i+4])
const meet=(a,b)=>a.some(x=>b.includes(x))
let trip=0
for(let a of A)for(let b of B)for(let c of C)
  if(meet(a,b)&&meet(b,c)&&meet(c,a)){
    ok(a.some(x=>b.includes(x)&&c.includes(x)))
    trip++
  }
ok(trip===8)
for(let t of [1,2,3,5,11]){
  let M=new Map(),rows=0
  for(let v of R(8))for(let i of R(t))for(let j of R(t))for(let d of [0,1]){
    let h=i+j+d, k=h%t
    let w=[A,B,C].map((D,r)=>
      (4*r+D.findIndex(e=>e.includes(v)))*t+[i,j,k][r])
    if(h>=t)w.push(12*t)
    rows++
    for(let u of w)for(let z of w)if(u<=z)add(M,edge(u,z))
  }
  ok(rows===16*t*t&&[...M.values()].every(x=>x%2===0))
  for(let r of R(12))ok(M.get(edge(r*t+(r>=8?t-1:0),12*t))===2)
  console.log("BQP",12*t+1,rows/2)
}
for(let L of [1,2,3,6]){
  const U=(h,i)=>9*h+i%3, W=(h,i)=>9*h+3+i%6
  let F=[], E=new Map(), base=new Map()
  function tri(a,b,c,r){
    F.push([a,b,c,r])
    for(let [x,y] of [[a,b],[b,c],[c,a]]) add(E,edge(x,y),x<y?r:-r)
  }
  tri(0,1,2,1)
  for(let h of R(L)){
    let u=i=>U(h,i), w=i=>W(h,i), z=i=>U(h+1,i), a=2**h
    for(let i of R(3)){
      tri(u(i),w(2*i),w(2*i+1),a)
      tri(u(i),w(2*i+1),w(2*i+2),a)
      tri(u(i),w(2*i+2),u(i+1),a)
    }
    for(let i of R(6)){
      tri(w(i),w(i+1),z(i+1),-a)
      tri(w(i),z(i+1),z(i),-a)
    }
  }
  tri(U(L,0),U(L,1),U(L,2),-(2**L))
  ok(F.length===21*L+2&&E.size===30*L+3&&[...E.values()].every(x=>x===0))
  let id=new Map([...E.keys()].map((e,i)=>[e,1n<<BigInt(i)]))
  for(let [a,b,c] of F){
    let x=id.get(edge(a,b))^id.get(edge(b,c))^id.get(edge(c,a))
    while(x){
      let z=x&(-x)
      if(!base.has(z)){base.set(z,x);break}
      x^=base.get(z)
    }
  }
  ok(base.size===F.length-1)
  let D=3*F.reduce((s,f)=>s+Math.abs(f[3]),0)
  ok(D===66*2**L-60)
  console.log("cylinder",L,F.length,base.size,D)
}
