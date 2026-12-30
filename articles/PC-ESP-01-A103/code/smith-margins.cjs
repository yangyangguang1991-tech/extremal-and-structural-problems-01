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
 for(let i=1;i<=n;i++){
   let u=node(0),v=node(1)
   links[i]=[0,1,2].map(t=>[u,v,t])
 }
 function attach(u,v,t,h){
   let i=Math.abs(h),a=links[i],j=a.findIndex(e=>e[2]!==t)
   let [p,m,r]=a.splice(j,1)[0],b=node(0),c=node(1)
   a.push([p,c,r],[b,c,3-r-t],[b,m,r])
   for(let w of [u,v]){
      let other=h>0?1-S[w]:S[w]
      wire(w,other?c:b,t,value(h))
   }
 }
 for(let [x,y,z] of eq){
   if(!z){
      assert(value(x)+value(y)===D)
      const a=node(0,3),b=node(1,3)
      attach(a,b,0,x);attach(a,b,0,y)
      continue
   }
   assert(value(x)+value(y)+value(z)===D)
   let a=node(0),b=node(1),c=node(1),d=node(0)
   for(let [u,v] of [[a,b],[c,d]])edge(u,v,[value(z),value(x),value(y)])
   attach(a,c,0,x);attach(a,c,2,-y);attach(b,d,0,-z);attach(b,d,1,y)
 }
 for(let i=1;i<=n;i++)for(let [p,m,t] of links[i])wire(p,m,t,nums[i])
 return {S,P,E,D}
}

// Use no path labels in the integer elimination.
// Each row and each column stores just its nonzero entries.
function smith({S,P,E,D}){
 const n=S.length, e=E.length, rows=Array.from({length:3*n+e},()=>new Map()),cols=[]
 const sums=P.map(()=>[0,0,0]), seen=new Set(), candidates=[]
 function set(i,j,x){
    if(x===0n){rows[i].delete(j);cols[j].delete(i);return}
    rows[i].set(j,x);cols[j].set(i,x)
    if(x===1n||x===-1n)candidates.push([i,j])
 }
 E.forEach(([a,b,v],h)=>{
    assert(S[a]===0&&S[b]===1&&!seen.has(a+","+b))
    seen.add(a+","+b)
    assert(v.reduce((x,y)=>x+y,0)===D)
    for(let t=0;t<3;t++){
       const ok=P[a]&P[b]&(1<<t)
       sums[a][t]+=v[t];sums[b][t]+=v[t]
       assert(Number.isSafeInteger(v[t]))
       if(!ok){assert(v[t]===0);continue}
       assert(v[t]>0&&v[t]<D)
       let j=cols.push(new Map())-1
       for(let i of [3*a+t,3*b+t,3*n+h])set(i,j,1n)
    }
 })
 for(let v=0;v<P.length;v++)for(let k=0;k<3;k++)
    assert(sums[v][k]===((P[v]>>k&1)?D:0))
 let pivots=0
 while(candidates.length){
   let [i,j]=candidates.pop(),p=rows[i].get(j)
   if(p!==1n&&p!==-1n)continue
   pivots++
   for(let [k,a] of [...cols[j]])if(k!==i){
      for(let [l,b] of rows[i]) {
        const v=(rows[k].get(l)||0n)-a*p*b
        set(k,l,v)
      }
   }
   assert(cols[j].size===1)
   for(let l of [...rows[i].keys()])set(i,l,0n)
 }
 // Clear the residual block by Euclidean row and column operations.
 const J=cols.flatMap((c,j)=>c.size?[j]:[])
 const B=rows.filter(r=>r.size).map(r=>J.map(j=>r.get(j)||0n))
 const width=J.length
 assert(pivots+width===cols.length&&B.length>=width&&width>0)
 for(let k=0;k<width;k++){
    let i0=-1,j0=-1
    for(let i=k;i<B.length&&i0<0;i++)for(let j=k;j<width;j++)if(B[i][j]){i0=i;j0=j;break}
    assert(i0>=0)
    ;[B[k],B[i0]]=[B[i0],B[k]]
    for(let row of B)[row[k],row[j0]]=[row[j0],row[k]]
    for(;;){
      const d=B[k][k]
      let restart=false
      for(let i=k+1;i<B.length;i++)if(B[i][k]){
         const a=B[i][k]/d
         for(let j=k;j<width;j++)B[i][j]-=a*B[k][j]
         if(B[i][k]){[B[i],B[k]]=[B[k],B[i]];restart=true;break}
      }
      if(restart)continue
      for(let j=k+1;j<width;j++)if(B[k][j]){
         const a=B[k][j]/d
         for(let i=k;i<B.length;i++)B[i][j]-=a*B[i][k]
         if(B[k][j]){
            for(let row of B)[row[j],row[k]]=[row[k],row[j]]
            restart=true;break
         }
      }
      if(restart)continue
      const bad=B.findIndex((row,i)=>i>k&&row.some((v,j)=>j>k&&v%d!==0n))
      if(bad<0)break
      for(let j=k;j<width;j++)B[k][j]+=B[bad][j]
    }
    const diag=B[k][k]<0n?-B[k][k]:B[k][k]
    assert(diag===(k===width-1?BigInt(D):1n))
 }
 for(let i=0;i<B.length;i++)for(let j=0;j<width;j++)assert(i===j||B[i][j]===0n)
 return [n+3,cols.length,pivots+width-1,String(D)]
}
let count=0,cells=0
for(const m of [...Array.from({length:63},(_,i)=>i+2),97,127,257,997,1009,65537,1000003]){
 const nums=[m,1],eq=[]
 let r=1
 function add(i,j){
   let u=nums.push(nums[i]+nums[j])-1
   eq.push([i,j,-u]);return u
 }
 if(m===2)eq.push([1,1])
 else {
    for(let b of (m-2).toString(2).slice(1)){
        r=add(r,r)
        if(b==="1")r=add(r,1)
    }
    eq.push([r,1,1])
 }
 const [vertices,allowed,units,divisor]=smith(encode(nums,eq))
 if([2,3,4,5,7,11,13,31,64,97,257,65537,1000003].includes(m))
    console.log(m,vertices,allowed,units,divisor)
 count++;cells+=allowed
}
console.log("Verified",count,"systems and",cells,"allowed cells.")
