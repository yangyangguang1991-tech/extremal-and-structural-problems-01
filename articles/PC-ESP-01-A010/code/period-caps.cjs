function polygonTest(){
 const M=60,bases=[[[0,0],[4,0],[0,1],[2,1]],[[0,0],[6,0],[0,1]],[[-2,0],[2,0],[0,1]],[[-2,0],[2,0],[0,1]]]
 const points=bases.flatMap((b,j)=>b.map(([x,z])=>{let u=5*x+z,v=-4*x-z;for(let t=0;t<j;t++)[u,v]=[2*M-v,u];return [u,v]}))
 const sorted=points.sort(([x,y],[u,v])=>x-u||y-v)
 function cross([x,y],[u,v],[s,t]){return (u-x)*(t-y)-(v-y)*(s-x)}
 function chain(list){let a=[];for(const pt of list){while(a.length>1&&cross(a[a.length-2],a[a.length-1],pt)<=0)a.pop();a.push(pt)}return a.slice(0,-1)}
 const hull=[...chain(sorted),...chain([...sorted].reverse())]
 function count(k){let sum=0;const h=hull.map(([x,y])=>[k*x,k*y]);for(let y=Math.min(...h.map(p=>p[1]))&~1;y<=Math.max(...h.map(p=>p[1]));y+=2){
 let min=-Infinity,max=Infinity,ok=true;for(let j=0;j<h.length;j++){const [a,b]=h[j],[u,v]=h[(j+1)%h.length];const r=(u-a)*(y-b)+(v-b)*a;if(v>b)max=Math.min(max,Math.floor(r/(2*(v-b))));else if(v<b)min=Math.max(min,Math.ceil(r/(2*(v-b))));else if(r<0)ok=false}
 if(ok)sum+=Math.max(0,max-min+1)
 }return sum}
 const counts=Array.from({length:14},(_,i)=>count(i+1))
 return {hull,counts}
}
const poly=polygonTest()
if(poly.hull.length!==13 || poly.counts.some((v,i)=>{
  const k=i+1
  return 2*v!==9321*k*k+(10-k%2)*k+2
}))throw Error("polygon test")
console.log(JSON.stringify(poly))
function certificate(n,p,i){
  const D=p-1,L=n-i,P=BigInt(p)
  let f=Array.from({length:p},(_,j)=>j===0?P-1n:-1n),den=P
  for(let m=0;m<L;m++){
    let g=[0n];for(let j=1;j<p;j++)g.push(g[j-1]-f[j-1])
    let s=g.reduce((a,b)=>a+b,0n)
    f=g.map(v=>P*v-s);den*=P
  }
  for(let d=1;d<p;d++)if(f.every((v,j)=>v===f[(j+d)%p]))throw Error("period")
  function cap(k,h,mode){
    const R=D*k
    let a=Array(R+1).fill(1n)
    for(let j=0;j<n-1;j++){
      let step=j===n-2&&mode===2?D:1
      let mult=j===n-2?[1n,3n,2n][mode]:1n
      let next=[],b=BigInt(j<h?k+1:1)
      for(let t=0;t<=R;t++)next.push(b*a[t]+(t>=step?next[t-step]+(mult-b)*a[t-step]:0n))
      a=next
    }
    let sum=0n;for(let t=R;t>=0;t-=p)sum+=a[t]
    return sum
  }
  let values=[]
  for(let k=1;k<=(n+1)*p;k++){
    let C=0n,b=1n
    for(let h=0;h<=i;h++){
      C+=b*((i-h)%2===0?cap(k,h,0):cap(k,h,1)+2n*cap(k,h,2))
      b=b*BigInt(i-h)/BigInt(h+1)
    }
    values.push(den*C-BigInt(k)**BigInt(i)*f[k%p])
  }
  for(let j=0;j<=n;j++)values=values.slice(1).map((v,t)=>v-values[t])
  if(values.some(x=>x!==0n))throw Error("count")
}
let tests=0
for(let n=2;n<=6;n++)for(let p=2;p<=10;p++)for(let i=0;i<n;i++){certificate(n,p,i);tests++}
console.log(tests)
