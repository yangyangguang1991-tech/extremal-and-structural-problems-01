"use strict";
// Proposed pairs are an upper overlap in thousandths and a purity in millionths.
// Each pair is proved by subdivision before any use in the rank bound.
const targets=[[710,712647],[720,714989],[730,717367],[735,718570],[740,719783],[742,720270],[744,720760],[746,721250],[747,721496],[748,721742],[749,721989],[750,722236],[751,722483],[752,722731],[753,722979],[754,723227],[756,723726],[758,724225],[760,724726],[765,725986],[770,727255],[775,728534],[785,731122],[795,733750],[805,736420],[815,739132],[825,741890],[835,744696],[845,747551],[855,750052],[875,753942],[890,761786],[910,779757],[930,807444],[950,846136],[970,897184],[990,962004],[1000,1000000]].map(r=>r.map(BigInt))
const need=ok=>{if(!ok)throw Error("unproved cell")}
const min=(a,b)=>a<b?a:b
const max=(a,b)=>a>b?a:b
function lowerRoot(n){
  if(!n)return 0n
  let k=1n<<BigInt(Math.ceil(n.toString(2).length/2))
  while(k*k>n)k=(k+n/k)/2n
  need(k*k<=n && n<(k+1n)**2n)
  return k
}
function count(r){
  let a=0n,b=0n,c=0n,d=0n,e=1n
  for(const x of (r-1n).toString(2)){
    if(x==="1"){
      const spill=8n*b+4n*c+2n*d+e
      a=16n*a+spill
      b=8n*(b+c)
      c=4n*c+12n*d
      d=2n*d+14n*e
    }else{
      a*=16n;b*=8n;c*=4n;d*=2n
    }
  }
  return a+b+c+d+e
}
let atoms=0, massDepth=0
function certify(l,h,F,Q,unit,depth){
  const cap=min(min(unit-l,h),2n*F-lowerRoot(l*(4n*F-l)))
  const d=unit**2n
  const v=h*h+(unit-h)*cap
  const u=max(0n,2n*l-unit)**2n
  const q=min(d/2n,d-u)
  if(1000000n*(v*d+(q-u)*(d-v))<=Q*d*d){
    atoms++
    massDepth=Math.max(massDepth,depth)
    return
  }
  need(depth<32)
  certify(2n*l,l+h,2n*F,Q,2n*unit,depth+1)
  certify(l+h,2n*h,2n*F,Q,2n*unit,depth+1)
}
for(const [F,Q] of targets)certify(0n,F,F,Q,1000n,0)
let ranks=0,rankDepth=0
function verify(a,b,p,depth){
  const row=targets.find(([t])=>t*a>=1000n*p && 2n*p*t>=1000n*b)
  need(row!==undefined)
  if(50n*row[1]*b**4n<=83n*1000000n*count(a)){
    ranks++
    rankDepth=Math.max(rankDepth,depth)
    return
  }
  need(depth<34)
  verify(2n*a,a+b,2n*p,depth+1)
  verify(a+b,2n*b,2n*p,depth+1)
}
verify(1n,2n,1n,0)
console.log(JSON.stringify({prices:targets.length,atoms,massDepth,ranks,rankDepth}))
