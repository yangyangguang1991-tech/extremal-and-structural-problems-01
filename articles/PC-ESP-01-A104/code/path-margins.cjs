"use strict"
// Literal h is x_h for positive h, and 1-x_{-h} for negative h.
// nums[0] is the common denominator. Other entries are numerators.
function assert(x){if(!x)throw Error("certificate failure")}
function encode(nums,eq){
 const D=nums[0],n=nums.length-1
 const value=h=>h>0?nums[h]:D-nums[-h]
 const vec=(t,x)=>{let a=[0,0,0];a[t]=x;a[(t+1)%3]=D-x;return a}
 let S=[],P=[],E=[],links=Array.from({length:n+1},()=>[])
 function node(side,pal=7){S.push(side);P.push(pal);return S.length-1}
 function edge(u,v,w){assert(S[u]!==S[v]);E.push(S[u]?[v,u,w]:[u,v,w])}
 function wire(u,v,t,x){
    let a=vec(t,x),b=vec(t,D-x),pal=(1<<t)|(1<<((t+1)%3))
    let w=node(1-S[u],pal);edge(u,w,a)
    if(S[u]===S[v])edge(w,v,b)
    else {let z=node(1-S[w],pal);edge(w,z,b);edge(z,v,a)}
 }
 // Record pairs of reflected equation ports before building the copy graphs.
 function attach(u,v,t,h){
    assert(S[u]!==S[v]&&h!==0)
    links[Math.abs(h)].push([u,v,t,h])
 }
 for(let [x,y,z] of eq){
   assert(value(x)+value(y)+value(z)===D)
   let a=node(0),b=node(1),c=node(1),d=node(0)
   for(let [u,v] of [[a,b],[c,d]])edge(u,v,[value(z),value(x),value(y)])
   attach(a,c,0,x);attach(a,c,2,-y);attach(b,d,0,-z);attach(b,d,1,y)
 }
 for(let i=1;i<=n;i++){
    const pairs=links[i],T=pairs.length,counts=[0,1,2].map(t=>pairs.filter(p=>p[2]===t).length)
    const H=Math.max(1,T-1,...counts)
    const a=Array.from({length:2*H},(_,j)=>node(j%2))
    const free=new Map(a.map(u=>[u,new Set([0,1,2])]))
    let internal=0
    function connect(u,v,t){
        assert(free.get(u).delete(t)&&free.get(v).delete(t))
        wire(u,v,t,nums[i]);internal++
    }
    if(!T)for(let t=0;t<3;t++)connect(a[0],a[1],t)
    else if(H===T){
        const ts=[0,1,2].filter(t=>!counts[t])
        assert(ts.length===2)
        for(let j=0;j<a.length;j++)connect(a[j],a[(j+1)%a.length],ts[j%2])
    } else {
        const remaining=counts.map(v=>H-v)
        let last=-1
        for(let j=0;j<a.length-1;j++){
            let t=[0,1,2].filter(t=>t!==last).sort((r,s)=>remaining[s]-remaining[r])[0]
            assert(remaining[t]-- > 0)
            connect(a[j],a[j+1],t);last=t
        }
        assert(remaining.every(v=>v===0))
    }
    assert(internal===3*H-T)
    for(let [u,v,t,h] of pairs)for(let w of [u,v]){
        const side=h>0?1-S[w]:S[w]
        const dst=a.find(q=>S[q]===side&&free.get(q).has(t))
        assert(dst!==undefined&&free.get(dst).delete(t))
        wire(w,dst,t,value(h))
    }
    assert(a.every(u=>free.get(u).size===0))
 }
 return {S,P,E,D}
}
// Reconstruct allowed cells from the line sums alone and compute a rank
// lower bound over F_1009. No encoded port or wire information is used.
function verify({S,P,E,D}){
 let seen=new Set(),sums=P.map(()=>[0,0,0]),piv=new Map(),cols=0
 const mod=x=>(x%1009+1009)%1009
 function insert(keys){
   let col=new Map(keys.map(x=>[x,1]))
   while(col.size){
     let k=Math.min(...col.keys()),c=col.get(k)
     if(!piv.has(k)){
       let r=1;while(mod(r*c)!==1)r++
       for(let [h,x] of col)col.set(h,mod(x*r))
       piv.set(k,col);return
     }
     for(let [h,x] of piv.get(k)){
       let y=mod((col.get(h)||0)-c*x)
       if(y)col.set(h,y);else col.delete(h)
     }
   }
 }
 E.forEach(([u,v,w],i)=>{
   assert(S[u]===0&&S[v]===1&&!seen.has(u+","+v));seen.add(u+","+v)
   assert(w[0]+w[1]+w[2]===D)
   for(let k=0;k<3;k++){
     let h=w[k];assert(Number.isSafeInteger(h)&&h>=0)
     sums[u][k]+=h;sums[v][k]+=h
     if(P[u]&P[v]&(1<<k)){cols++;insert([-(i+1),3*u+k,3*v+k])}
     else assert(h===0)
   }
 })
 for(let v=0;v<P.length;v++)for(let k=0;k<3;k++)
     assert(sums[v][k]===((P[v]>>k&1)?D:0))
 let c=S.filter(x=>!x).length,h=S.length-c
 return {D,c,h,edges:E.length,cols,rank:piv.size,free:cols-piv.size}
}
function point(p,q){
 let nums=[q,0,1],eq=[[1,1,-1]]
 function add(i,j){
   let u=nums.push(nums[i]+nums[j])-1;eq.push([i,j,-u]);return u
 }
 function mul(a){
   let z=2
   for(let bit of a.toString(2).slice(1)){z=add(z,z);if(bit==="1")z=add(z,2)}
   return z
 }
 eq.push([mul(q),1,1])
 let r=mul(p),g=encode(nums,eq)
 assert(nums[r]===p&&g.E.some(([u,v,x])=>x.includes(p)))
 return g
}
for(let [p,q] of [[1,2],[1,3],[2,5],[7,17],[43,97],[32768,65537]]){
 let v=verify(point(p,q));assert(!v.free);console.log(v)
}
let tri=verify(encode([3,1,1,1],[[1,2,3]]));assert(tri.free===2);console.log(tri)
function nullity(n,eq){
 let M=eq.map(e=>Array.from({length:n},(_,i)=>e.filter(x=>x===i+1).length-e.filter(x=>x===-i-1).length))
 let r=0
 for(let j=0;j<n;j++){
   let i=M.findIndex((v,t)=>t>=r&&v[j])
   if(i===-1)continue
   ;[M[r],M[i]]=[M[i],M[r]]
   for(let k=r+1;k<M.length;k++)if(M[k][j]){
     let a=M[r][j],b=M[k][j]
     for(let l=0;l<n;l++){
       assert(Number.isSafeInteger(a*M[k][l])&&Number.isSafeInteger(b*M[r][l]))
       M[k][l]=a*M[k][l]-b*M[r][l]
       assert(Number.isSafeInteger(M[k][l]))
     }
   }
   r++
 }
 return n-r
}
let seed=127,min=99,max=0,total=0
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
for(let j=0;j<120;j++){
 const nums=[11,1,2,3,4,5,6],eq=[],k=j%11
 function lit(){let r=rand(12);return r<6?r+1:5-r}
 while(eq.length<k){
   let e=[lit(),lit(),lit()]
   if(e.reduce((a,h)=>a+(h>0?nums[h]:11-nums[-h]),0)===11)eq.push(e)
 }
 let g=encode(nums,eq),v=verify(g)
 assert(v.free===nullity(6,eq))
 total+=v.cols;min=Math.min(min,v.free);max=Math.max(max,v.free)
}
console.log({total,min,max})
