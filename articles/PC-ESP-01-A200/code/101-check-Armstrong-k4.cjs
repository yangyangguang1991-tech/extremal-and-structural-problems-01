// Standalone Node.js 18+ verifier. GF(64) = F2[T]/(T^6+T+1).
function check(cond, msg) { if (!cond) throw new Error(msg) }
function mul(a,b) {
  let v=0
  while(b) {
    if (b&1) v ^= a
    b >>>= 1
    a <<= 1
    if (a&64) a ^= 67
  }
  return v
}
function pow(a,k) {
  let v=1
  for (;k>0;k--) v=mul(v,a)
  return v
}
const F=Array.from({length:64},(_,i)=>i)
check(new Set(F.slice(0,63).map(i=>pow(2,i))).size===63,'nonprimitive generator')
const F4=F.filter(a=>pow(a,4)===a), H=new Set()
for (const a of F4) for (const b of F4) H.add(a^mul(2,b))
check(F4.length===4 && H.size===16,'subspace')
const c=F4.find(a=>a>1)
check(F.every(x=>(pow(x,2)^x^c)!==0),'isotropic form')
const rows=new Map()
for(const a of F) for(const b of F) {
  if((a|b)===0 || !H.has(pow(a,2)^mul(a,b)^mul(c,pow(b,2)))) continue
  const row=F.map(x=>pow(mul(a,x)^b,3))
  row.push(pow(a,3))
  rows.set(row.join(','),row)
}
const C=Array.from(rows.values())
check(C.length===325,'code size')
for(let t=0;t<65;t++) check(new Set(C.map(r=>r[t])).size===21,'column alphabet')
const cnt=new Map(), hist=new Map()
for (let i=0;i<C.length;i++) for (let j=0;j<i;j++) {
  const common=[]
  for(let k=0;k<65;k++) if(C[i][k]===C[j][k]) common.push(k)
  check(common.length<=3,'excessive agreements')
  hist.set(common.length,1+(hist.get(common.length)||0))
  if(common.length===3) {
    const key=common.join(',')
    cnt.set(key,1+(cnt.get(key)||0))
  }
}
check(cnt.size===65*64*63/6,'missing witness')
const freqs={}
for(const n of cnt.values()) freqs[n]=1+(freqs[n]||0)
console.log(JSON.stringify({F4,c,q:21,n:65,rows:C.length,agreements:Object.fromEntries(hist),triples:cnt.size,witnesses:freqs}))
