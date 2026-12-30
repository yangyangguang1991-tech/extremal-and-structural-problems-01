// Exhaust all projective lines using the actual integer point weights.
// Field elements are encoded by ascending base-p digits.
function check(v,msg="check failed"){if(!v)throw Error(msg)}
function field(q){
 let p=q===4||q===8?2:q===9?3:q
 let poly=({4:[1,1],8:[1,1,0],9:[1,0]})[q]
 let b=poly?poly.length:1
 const digit=(x,j)=>Math.floor(x/p**j)%p
 function add(x,y){
  if(p===q)return (x+y)%p
  let t=0;for(let i=0;i<b;i++)t+=((digit(x,i)+digit(y,i))%p)*p**i
  return t
 }
 function mult(x,y){
  if(p===q)return x*y%q
  let z=Array(2*b-1).fill(0)
  for(let i=0;i<b;i++)for(let j=0;j<b;j++)z[i+j]+=digit(x,i)*digit(y,j)
  for(let i=2*b-2;i>=b;i--)for(let j=0;j<b;j++)z[i-b+j]-=z[i]*poly[j]
  return z.slice(0,b).reduce((s,d,i)=>s+((d%p+p)%p)*p**i,0)
 }
 const mul=Array.from({length:q},(_,x)=>Array.from({length:q},(_,y)=>mult(x,y)))
 for(let x=1;x<q;x++)check(new Set(mul[x]).size===q,"field")
 return {p,add,mul}
}
function crt(count,min,p=0){
 let primes=[]
 for(let n=min+1;primes.length<count;n++){
  let ok=n!==p
  for(let i=2;i*i<=n;i++)if(n%i===0)ok=false
  if(ok)primes.push(BigInt(n))
 }
 let m=primes.reduce((x,y)=>x*y,1n)
 let e=primes.map(t=>{let u=m/t,r=1n;while(u*r%t!==1n)r++;return u*r})
 return {m,e}
}
function test(k,q){
 const {p,add,mul}=field(q)
 const l=Array.from({length:k},(_,i)=>p>k?1:p**i)
 const low=crt(k+k*k,1,p),mid=crt(k-2,q),high=crt(k-2,q*l.reduce((s,d)=>s+d,0))
 const w=Array.from({length:k},(_,i)=>((mid.e[i-1]||0n)-(mid.e[i-2]||0n)+mid.m)%mid.m)
 w[0]=0n
 let cache=new Map()
 function weight(P){
  let idx=P.reduce((n,x)=>n*q+x,0)
  if(cache.has(idx))return cache.get(idx)
  let z=P.indexOf(1),a=0n,m=0n,g=0n,partial=0
  for(let i=0;i<k;i++){
   if(i<z)a+=low.e[i]
   if(!P[i])for(let h=0;h<=z;h++)a+=low.e[k+h*k+i]
   m+=w[i]*BigInt(P[i])
   if(i>=2)g+=high.e[i-2]*BigInt(partial*P[i])
   if(!P[i])partial+=l[i]
  }
  let v=1n+a+low.m*(m+mid.m*(g%high.m))
  cache.set(idx,v);return v
 }
 let W=new Set()
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){
  let x=Array(k).fill(0),y=x.slice(),free=[]
  x[i]=y[j]=1
  for(let h=i+1;h<k;h++)if(h!==j)free.push([x,h])
  for(let h=j+1;h<k;h++)free.push([y,h])
  for(let t=0;t<q**free.length;t++){
   let r=t
   for(let [row,col] of free){row[col]=r%q;r=Math.floor(r/q)}
   let sum=weight(y)
   for(let a=0;a<q;a++)sum+=weight(x.map((v,h)=>add(v,mul[a][y[h]])))
   check(!W.has(sum),"line collision")
   W.add(sum)
  }
 }
 check(W.size===(q**k-1)*(q**(k-1)-1)/((q*q-1)*(q-1)))
 check(cache.size===(q**k-1)/(q-1))
 console.log([k,q,cache.size,W.size])
}
for(let q of [2,3,4,5,7,8,9,11])test(4,q)
for(let q of [2,3,4,5,7])test(5,q)
for(let q of [2,3,4])test(6,q)

function hyper(k,q){
 const {p,mul,add}=field(q)
 const pairs=[]
 for(let j=1;j<k;j++)for(let i=0;i<j;i++)pairs.push([i,j])
 let fact=1
 for(let i=1;i<=k;i++)fact*=i
 let u=1,log=[]
 for(let g=1;g<q;g++){
  log=[]
  for(let i=0;i<q-1;i++){log[u]=i;u=mul[g][u]}
  if(log.filter(a=>a!==undefined).length===q-1)break
 }
 let H=1;for(let h=1;h<q;h++)if(fact%h===0&&(q-1)%h===0)H=h
 const low=crt(k+pairs.length,H,p),B=BigInt(k*q+1)
 const cols=pairs.flatMap(([i,j],t)=>Array.from({length:q-1},(_,a)=>{
  let z=a+1,c=1+Math.floor(log[z]/((q-1)/H))
  let weight=low.e[k+t]*BigInt(c)+low.m*B**BigInt(j-1)*BigInt(log[z])
  return {i,j,z,weight}
 }))
 let seen=new Set()
 for(let n=1;n<q**k;n++){
  let a=Array.from({length:k},(_,i)=>Math.floor(n/q**i)%q)
  if(a.find(Boolean)!==1)continue
  let val=0n
  for(let i=0;i<k;i++)if(!a[i])val+=low.e[i]
  for(let {i,j,z,weight} of cols)if(mul[a[i]][z]===a[j])val+=weight
  check(!seen.has(val),"hyperplane collision");seen.add(val)
 }
 check(seen.size===(q**k-1)/(q-1))
 console.log(["H",k,q,seen.size])
}
for(let k of [3,4,5])for(let q of [2,3,4,5,7,8,9,11])hyper(k,q)
