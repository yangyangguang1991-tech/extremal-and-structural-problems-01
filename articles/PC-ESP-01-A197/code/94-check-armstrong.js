function verifyLow(q) {
  const n=3*q-2
  const seed = q===3 ? [[0],[1,2,4],[3,5,6]] : [[0,1,3,5],[2,9],[4,8],[6,7]]
  const V=Array.from({length:n},(_,i)=>i)
  const columns=V.map(t=>V.map(x=>seed.findIndex(B=>B.includes((x-t+n)%n))))
  const used=new Set()
  for(let i=0;i<n;i++)for(let j=0;j<i;j++){
    const hit=V.filter(t=>columns[t][i]===columns[t][j])
    if(hit.length!==2||used.has(hit.join(',')))throw Error('lower bound check failed')
    used.add(hit.join(','))
  }
  return {q,n,verifiedPairs:used.size}
}

function search(q) {
  const n=3*q, H=n*(n-1)/2, target=n-1, parts=[]
  const maps=Array.from({length:n},()=>new Int32Array(n))
  let index=0
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)maps[i][j]=maps[j][i]=index++
  const tag=p=>p.map(a=>a.slice().sort((x,y)=>x-y)
    .map(a=>String.fromCharCode(65+a)).join('')).sort().join('')
  function triples(L,f){
    if(!L.length){f([]);return}
    for(let i=1;i<L.length;i++)for(let j=i+1;j<L.length;j++){
      const t=[L[0],L[i],L[j]]
      triples(L.filter((_,k)=>k&&k!==i&&k!==j),p=>f([t,...p]))
    }
  }
  triples(Array.from({length:n},(_,i)=>i),ps=>{
    const vec=[], m=new Int32Array(3)
    for(const [i,j,k] of ps)vec.push(maps[i][j],maps[j][k],maps[k][i])
    for(const x of vec)m[x>>>5]|=1<<(x%32)
    parts.push({ps,vec,m,tag:tag(ps)})
  })
  const keys=new Map(parts.map((p,i)=>[p.tag,i])), ms=parts.map(p=>p.m)
  const wt=x=>{
    x-=(x>>>1)&0x55555555
    x=(x&0x33333333)+((x>>>2)&0x33333333)
    return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24
  }
  const overlap=(a,b)=>wt(a[0]&b[0])+wt(a[1]&b[1])+wt(a[2]&b[2])
  function perms(A,F){
    if(!A.length){F([]);return}
    for(const i of A)perms(A.filter(j=>j!==i),p=>F([i,...p]))
  }
  const action=(p,g)=>keys.get(tag(p.ps.map(l=>l.map(i=>g[i]))))
  const autos=[]
  perms(parts[0].ps,g=>{
    const sub=(i,t)=>{
      if(i===q){autos.push(t);return}
      perms(g[i],p=>sub(i+1,[...t,...p]))
    }
    sub(0,[])
  })
  const vis=new Set(), cases=[]
  for(let i=1;i<parts.length;i++){
    if(vis.has(i))continue
    const p=parts[i], cap=overlap(ms[0],ms[i])
    if(cap<2||cap>3)continue
    const st=[]
    let size=0
    for(const g of autos){
      const j=action(p,g)
      if(!vis.has(j))size++
      vis.add(j)
      if(j===i)st.push(g)
    }
    if(size*st.length!==autos.length)throw Error('orbit-stabilizer check failed')
    const rem=[]
    for(let k=1;k<parts.length;k++){
      const a=ms[k],b=ms[0],c=ms[i]
      if((a[0]&b[0]&c[0])|(a[1]&b[1]&c[1])|(a[2]&b[2]&c[2]))continue
      const w0=overlap(a,b),w1=overlap(a,c)
      if(w0===0||w1===0||w0+cap>4||w1+cap>4)continue
      rem.push(k)
    }
    const seen=new Set(),third=[]
    for(const k of rem){
      if(cap===2&&overlap(ms[k],ms[0])!==2)continue
      if(seen.has(k))continue
      third.push(k)
      for(const g of st)seen.add(action(parts[k],g))
    }
    const stats=Array(target+1).fill(0)
    const freq=new Int32Array(H)
    function traverse(U,A,budget,cover){
      const last=U[U.length-1],ma=ms[last]
      stats[U.length]++
      if(U.length===target)throw Error('solution found '+U.map(k=>parts[k].tag))
      let p=0,b=0,c=0
      for(const d of U.slice(0,-1)){
        const z=ms[d]
        p|=z[0]&ma[0]; b|=z[1]&ma[1]; c|=z[2]&ma[2]
      }
      const B=[]
      for(const x of A){
        const mx=ms[x]
        if((mx[0]&p)|(mx[1]&b)|(mx[2]&c))continue
        let used=0
        for(let h=0;h<U.length;h++){
          const w=overlap(mx,ms[U[h]])
          if(w===0||w>Math.min(budget[h]+1,cap)){used=9;break}
          used+=w-1
        }
        if(used<=2)B.push(x)
      }
      if(B.length<target-U.length)return
      for(const x of parts[last].vec)cover[x]++
      freq.fill(0)
      for(const x of B)for(const y of parts[x].vec)freq[y]++
      let smallest=Infinity,chosen=-1
      for(let y=0;y<H;y++){
        if(cover[y]>=2)continue
        if(freq[y]<2-cover[y]){chosen=-1;break}
        if(freq[y]<smallest){smallest=freq[y];chosen=y}
      }
      if(chosen!==-1){
        const rest=B.slice()
        for(const x of B){
          const mask=ms[x]
          if(!(mask[chosen>>>5]&(1<<(chosen%32))))continue
          rest.splice(rest.indexOf(x),1)
          let left=2
          const next=U.map((j,l)=>{
            const cost=overlap(mask,ms[j])-1
            left-=cost
            return budget[l]-cost
          })
          next.push(left)
          traverse([...U,x],rest,next,cover)
        }
      }
      for(const x of parts[last].vec)cover[x]--
    }
    for(const k of third){
      const a=overlap(ms[0],ms[k]),b=overlap(ms[i],ms[k]),cover=new Int16Array(H)
      for(const x of parts[0].vec)cover[x]++
      for(const x of parts[i].vec)cover[x]++
      traverse([0,i,k],rem,[4-cap-a,4-cap-b,4-a-b],cover)
    }
    cases.push({i,cap,tag:p.tag,size,stab:st.length,remaining:rem.length,
      third:third.length,nodes:stats.reduce((x,y)=>x+y,0),stats})
  }
  return {q,partitions:parts.length,group:autos.length,cases}
}

function verifyODC(q) {
 const n=3*q,m=n-1,E=n*m/2,edges=[],P=[]
 for(let i=0;i<n;++i)for(let j=0;j<i;++j)edges.push([j,i])
 function gen(l,sz){
   if(l.length===n){
     const g=edges.flatMap(([a,b],i)=>l[a]===l[b]?[i]:[])
     P.push({v:l,g})
     return
   }
   for(let a=0;a<Math.min(q,sz.length+1);a++){
     if(sz[a]===3)continue
     const t=sz.slice()
     t[a]=(t[a]||0)+1
     gen([...l,a],t)
   }
 }
 gen([],[])
 const A=P[0],orbits=new Map()
 function key(x){
   const tab=Array.from({length:q},()=>Array(q).fill(0))
   x.v.forEach((c,i)=>tab[Math.floor(i/3)][c]++)
   let low=null
   function step(L,C){
     if(!C.length){
       const s=tab.map(row=>L.map(i=>row[i]).join('')).sort().join('')
       if(low===null||low>s)low=s
       return
     }
     for(let i of C)step([...L,i],C.filter(x=>x!==i))
   }
   step([],Array.from({length:q},(_,i)=>i))
   return low
 }
 const common=(x,y)=>x.g.reduce((c,i)=>c+(y.g.includes(i)?1:0),0)
 for(let x of P){
   let a=common(x,A)
   if(a>=2&&a<=3){
     let id=key(x)
     if(!orbits.has(id))orbits.set(id,[x,a,0])
     orbits.get(id)[2]++
   }
 }
 const answer=[]
 for(const [id,[B,cap,count]]of orbits){
   const C=P.filter(x=>{
     if(x.g.some(e=>A.g.includes(e)&&B.g.includes(e)))return false
     const a=common(x,A),b=common(x,B)
     return a>0&&b>0&&a<=4-cap&&b<=4-cap
   })
   const l=Math.ceil(C.length/32),fresh=()=>new Uint32Array(l)
   const inc=edges.map(fresh),ok=C.map(fresh),single=C.map(fresh),init=fresh()
   const use=new Uint8Array(E)
   for(let e of [...A.g,...B.g])use[e]++
   C.forEach((x,i)=>{
     init[i>>5]|=1<<(i%32)
     for(let e of x.g)inc[e][i>>5]|=1<<(i%32)
   })
   const wc=x=>{
     x-=(x>>>1)&0x55555555
     x=(x&0x33333333)+((x>>>2)&0x33333333)
     return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24
   }
   C.forEach((x,i)=>{
     const z=new Int8Array(E)
     for(let e of x.g)z[e]=1
     for(let j=0;j<i;j++){
       let w=0
       for(let e of C[j].g)w+=z[e]
       if(w===1){single[j][i>>5]|=1<<(i%32); single[i][j>>5]|=1<<(j%32)}
       if(w>=1&&w<=cap){
         ok[j][i>>5]|=1<<(i%32)
         ok[i][j>>5]|=1<<(j%32)
       }
     }
   })
   const stats=new Array(n).fill(0),Bs=Array.from({length:n},fresh)
   const trail=[]
   function run(S,t){
     stats[t]++
     if(t===m)return true
     for(const x of [A,B]) {
       let free=0
       for(const e of x.g)if(use[e]===1)free++
       if(free<m-t)return false
     }
     for(const i of trail){
       let free=0
       for(const e of C[i].g)if(use[e]===1)free++
       if(free<m-t)return false
       if(free===m-t){
         const U=single[i]
         for(let a=0;a<l;a++)S[a]&=U[a]
       }
     }
     let best=1e8,p=-1
     for(let e=0;e<E;e++)if(use[e]===1){
       const F=inc[e]
       let score=0
       for(let a=0;a<l&&score<best;a++)score+=wc(F[a]&S[a])
       if(!score)return false
       if(score<best){best=score;p=e}
     }
     if(p<0)return false
     const T=Bs[t]
     for(let a=0;a<l;a++){
       let mask=inc[p][a]&S[a]
       while(mask){
         const i=(a<<5)+(31-Math.clz32(mask&(-mask)))
         mask&=mask-1
         const M=ok[i]
         for(let b=0;b<l;b++)T[b]=M[b]&S[b]
         for(const e of C[i].g)if(++use[e]===2){
           const F=inc[e]
           for(let b=0;b<l;b++)T[b]&=~F[b]
         }
         trail.push(i)
         if(run(T,t+1))return true
         trail.pop()
         for(const e of C[i].g)use[e]--
       }
     }
     return false
   }
   const yes=run(init,2)
   answer.push([id,cap,count,C.length,yes,stats])
   if(yes)return [answer,trail]
 }
 return answer
}

for (const q of [3,4]) {
  console.log("lower",JSON.stringify(verifyLow(q)))
  console.log("A",JSON.stringify(search(q)))
  const check=verifyODC(q)
  console.log("B",JSON.stringify(check))
  if(!check.every(row=>row[4]===false))throw Error("second search found a solution")
}
