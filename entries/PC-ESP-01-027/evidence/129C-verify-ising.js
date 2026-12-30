function *permutations(s){if(s.length==0){yield [];return}for(let i of s)for(let p of permutations(s.filter(x=>x!==i)))yield [i,...p]}
function cases(m,g){
const perms=[...permutations(Array.from({length:m},(_,i)=>i))],id=perms[0],S=perms.filter(p=>!p[0])
const vert=g?[[0,1,2,3]]:[...permutations([1,2,3])].map(p=>[0,...p])
const E=g?
  [[0,1],[0,2],[2,3],[0,1],[1,3],[2,3]]:[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]
const ords=g?
  [[0,1,2,3,4,5],[3,1,2,0,4,5],[0,1,5,3,4,2],[3,1,5,0,4,2]]:[[0,1,2,3,4,5]]
const inv=p=>id.map(i=>p.indexOf(i)),prod=(p,q)=>q.map(x=>p[x])
let R=[]
for(let a of perms)for(let b of perms)for(let c of perms){
 const P=[id,id,id,a,b,c],w=P.slice(3).flat().join('')
 let V=new Set([0]);
 for(let v of V)for(let p of P)V.add(p[v]);
 if(V.size!==m)continue
 let min=w
 for(let O of ords)for(let W of vert)for(let s of S){
   let L=[s],r=''
   for(let i of O){
      let [u,v]=E[i],x=W[u],y=W[v],j=E.findIndex(([h,k])=>(x===h&&y===k)||(y===h&&x===k))
      if(g)j=i  
      let p=x<y?P[j]:inv(P[j])
      let t=prod(p,L[u]);if(L[v])r+=prod(inv(L[v]),t).join('');else L[v]=t
   }
   if(r<min)min=r
 }
 if(min===w)R.push([w,E.map(([u,v],j)=>[u,v,P[j]])])
}
return R}

function sym(m,edges,n=4,tuple=[0,1,2,3]){
const E=edges.length, p=2*m+3, N=p**E,pow=Array.from({length:E},(_,i)=>p**i)
let maxabs=0
function check(a){
  for(let x of a){
    if(!Number.isSafeInteger(x)||x<0)throw Error("bad "+x)
    maxabs=Math.max(maxabs,x)
  }
  return a
}
const sum=(a,b,c=1)=>{for(let i=0;i<a.length;i++)a[i]+=c*b[i];return a}
const mul=(a,b)=>{
const I=[],J=[]
for(let i=0;i<N;i++){if(a[i])I.push(i);if(b[i])J.push(i)}
let y=new Float64Array(N)
for(let i of I)for(let j of J)y[i+j]+=a[i]*b[j]
return check(y)}
function raw(d){
let arr=Array.from({length:8},()=>new Float64Array(N))
for(let state=0;state<2**(d*n-1);state++){
const spin=(v,s)=>(state>>(d*v+s)&1)?-1:1
let indices=[0],coeff=[1]
for(let k=0;k<E;k++){
let [u,v,P]=edges[k]
let D=0
for(let j=0;j<d;j++)if(spin(u,j)===spin(v,d===1?0:P[j]))D++
let len=indices.length,bi=1
for(let f=1;f<=D;f++){
  bi=bi*(D-f+1)/f
  for(let h=0;h<len;h++){
    indices.push(indices[h]+pow[k]*f)
    coeff.push(coeff[h]*bi)
  }
}
}
let [a,b,c,e]=tuple.map((v,i)=>i===0?spin(v,0):Array.from({length:d},(_,j)=>spin(v,j)).reduce((x,y)=>x+y))
let w=[1,a*b,c*e,a*c,b*e,a*e,b*c,a*b*c*e]
for(let h=0;h<8;h++)for(let j=0;j<indices.length;j++)arr[h][indices[j]]+=w[h]*coeff[j]}
let [Z,A,B,C,D,F,G,I]=arr.map(check)
return [mul(Z,Z),check(sum(check(sum(sum(mul(A,B),mul(C,D)),mul(F,G))),mul(Z,I),-1))]
}
let [Z1,C1]=raw(1),[Zm,Cm]=raw(m)
let res=sum(mul(Z1,Cm),mul(Zm,C1),-1)
let count=0,max=0
for(let v of check(res))if(v){count++;max=Math.max(max,v)}
if(!count)throw Error("zero")
return {count,max,maxabs}
}
for(let m of [2,3])for(let g of [0,1]){
  let list=cases(m,g),total=0,M=0,H=0
  for(let [w,edges] of list){
    let z=sym(m,edges)
    total+=z.count
    M=Math.max(M,z.max)
    H=Math.max(H,z.maxabs)
  }
  console.log(m,g,list.length,total,M,H)
}
