// Valid for tiny prime examples only. The proof has no such size restriction.
function build(p){
 const unit=(1<<p)-2
 const labels=s=>Array.from({length:p-1},(_,j)=>j+1).filter(j=>(s>>j)&1).join(',')||'empty'
 const lists=[]
 function polys(d,cap,fn){
  function rec(i,last,N,a){
   if(a.length===d+1){fn(a);return}
   for(let j=i;j<p;j++){
    let w=last===j?N+1:1;if(w>cap)continue
    let b=[0,...a];for(let k=0;k<a.length;k++)b[k]=(b[k]-a[k]*j+p*p)%p
    rec(j,j,w,b)
   }
  }
  rec(0,-1,0,[1])
 }
 let starts=[0,unit]
 for(let q=2;q<p;q++){
  let t=0,M=new Map()
  polys(q,q,P=>{
   if(t===unit)return
   let k=P.slice(1,-1).join(','),s=M.get(k)||0
   for(let j=0;j<p;j++)if(s>>j&1)t|=(1<<((P[0]-j+p)%p))|(1<<((j-P[0]+p)%p))
   M.set(k,s|(1<<P[0]))
  })
  starts.push(t)
 }
 starts.push(0)
 let cache=new Map()
 function go(T,e,cap=p){
  if(!T||T===unit)return T
  let key=T+':'+e+':'+cap;if(cache.has(key))return cache.get(key)
  let out=0
  polys(p-1-e,cap,P=>{
   if(out===unit)return
   let values=0
   for(let x=0;x<p;x++)values|=1<<P.reduceRight((v,a)=>(v*x+a)%p,0)
   for(let t=1;t<p;t++){
    let ok=true
    for(let j=1;j<p;j++)if((values>>j&1)&&!(T>>(t*j%p)&1)){ok=false;break}
    if(ok)out|=1<<t
   }
  })
  cache.set(key,out)
  return out
 }
 function calc(n){
  if(n===1)return 0
  let a=[],m=n-1,N=0
  while(m){a.push(m%p);m=Math.floor(m/p);if(m)N+=1+m}
  let cap=1+a.pop(),T=starts[cap]
  while(a.length){T=go(T,a.pop(),cap);cap=p}
  return N+(T===0?1:0)
 }
 let states=new Set()
 const table=(T,b)=>Array.from({length:p},(_,e)=>{let s=go(T,e,b);states.add(s);return labels(s)})
 let first=starts.slice(2).map((T,i)=>[labels(T),table(T,i+2)])
 for(let s of states)lists.push([labels(s),table(s,p)])
 return {first,lists,calc}
}
for(let p of [5,7]){
 let {first,lists,calc}=build(p)
 show({p,first,lists,example:Array.from({length:30},(_,j)=>calc(j+1))})
}

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
