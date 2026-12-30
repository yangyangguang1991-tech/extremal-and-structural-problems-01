'use strict'
// Integer interval verification of the comparison with the first row in frequency.
// Run with Node.js 18 or later.
const blocks=[[1060,1110,1,2000,3719,296],[1110,1560,1,1000,1847,294],[1560,1760,1,1000,1809,288],[1760,1860,1,1000,1778,283],[1860,1910,1,1000,1746,278],[1910,1950,1,1000,1715,273],[1950,1963,1,1000,1658,264]]
const columns=(q)=>{
 let U=10n**15n, P=1000n,T=400n,scaled=10n**6n
 const r=(n,d)=>n*U/d
 let logm=new Map(),em=new Map()
 function exp(x,up=false){
 let key=up?-x:x
 if(em.has(key))return em.get(key)
 let v=U
 if(x<0n||x>6n*U)throw Error(x)
 for(let j=40n;j>0n;j--)v=U+x*v/(U*j)+BigInt(up)
 v+=up?2n:0n;em.set(key,v);return v
 }
 function log(a,b){
 let key=a.toString()+'/'+b.toString();if(logm.has(key))return logm.get(key)
 let n=a-b,d=a+b,den=d**81n
 let num=0n,l=1n;for(let i=1n;i<=81n;i+=2n)l*=i;
 den*=l
 for(let j=1n;j<=81n;j+=2n)num+=2n*n**j*d**(81n-j)*U*l/j
 let approx=num/den
 logm.set(key,approx);return approx
 }
 function root(x){
 let v=U
 for(;;){let w=(v+x/v)/2n;if(w>=v)return v;v=w}
 }
 const lim=(i,k,newer)=>{
 let p=i*U/P, m1=2n*P-i-1n,m2=2n*P-i
 let d=r(m1,i+1n),e=(m2*U+i-1n)/i
 let A=r(m1*(i+1n-m1),(i+1n)**2n),B=r(m2*(i-m2),i**2n)
 let m=A<B?A:B
 let u=newer?m*(422n*U+97n*(U-e))/(1000n*U):42n*m/100n
 let b=U+u+u*u/(2n*U)
 if(newer)b+=u*u*u/(6n*U*U)
 let D=newer?((2n*U-d)*(U-d)+2n*U-1n)/(2n*U):2n*U-d
 b+=b*m/(2n*(k+1n)*U/T+D)
 let a=b*b*exp(2n*d*log(2n*k,T)/U)/(U*exp(2n*(k+1n)*U/T,true))
 if(a<0n||a>=U)throw Error(a)
 let l=U-(U*U-1n)/exp(i*k*U/(P*T))-1n
 let R=root((U-a)*U)+1n,H=U*(U-R)/(U+R)
 let first=U+i*H/P+i*(i-P)*H*H/(2n*P*P*(U+H))
 let x=(i-P)*a/P
 let second=U+i*x*(4n*P*U-(2n*P-i)*x)/(8n*P*P*U)
 if(newer){
 let z=1n
 second=U
 let F=1n
 for(let j=1n;j<=6n;j++){
 z*=p+(j-2n)*U; F*=j;
 if(j%2n==0n)second+=z*a**(j/2n)/(F*U**(j+j/2n-1n))
 }
 }
 return l*(first>second?first:second)/(U*scaled)
 }
 let gam=10n*log(2n,1n)+log(1025n,1024n),g2=0n;
 for(let i=2n;i<=1025n;i++){gam-=(U+i-1n)/i;g2+=(U+2n*i*i-1n)/(2n*i*i)}
 if(gam<=422n*U/1000n || gam-g2<=97n*U/1000n)throw Error('gamma')
 console.log('Gamma bounds',Number(gam),Number(gam-g2))
 let prev=[]
 for(let i=1060n;i<1963n;i++)prev.push(lim(i,753n,false))
 let out=[]
 for(let [lo,hi,steps,tmesh,start] of q){
 P=1000n*BigInt(steps);T=BigInt(tmesh)
 for(let x=lo;x<hi;x+=50){
 let best=1e10,worst=[0,0]
 for(let i=x*steps;i<Math.min(x+50,hi)*steps;i++){
 let old=prev[Math.floor(i/steps)-1060]
 for(let j=start;j<=(1885*tmesh/1000);j++){
 let gap=Number(lim(BigInt(i),BigInt(j),true)-old)
 if(gap<best){best=gap;worst=[i,j]}
 }}
 if(best<=0)throw Error('Comparison failed')
 out.push([x,Math.min(x+50,hi),best,...worst])
 }}
 return out
}
const independent=(groups)=>{
const s=10n**25n,m=1n<<40n
const up=(a,b)=>(a+b-1n)/b
const root=x=>{let a=s*4n;for(;;){let b=(a+x/a)>>1n;if(b>=a)return a;a=b}}
const roots=new Map()
function pw(n,u,v,upper){
 const key=upper?-n:n
 if(!roots.has(key)){
  let x=n*s/4000n,src=[]
  for(let i=0;i<=44;i++){
   src.push(x)
   x=root(x*s)+BigInt(upper)
  }
  roots.set(key,src)
 }
 let val=s
 let j=0
 for(let x of roots.get(key)){
  if (u>=v){val=upper?up(val*x,s):val*x/s;u-=v}
  u*=2n;j++
 }
 if(upper&&u)val=up(val*roots.get(key)[44],s)
 return val
}
function step(n){
 let a=s+n/m
 // Positive n gives a lower bound on exp(x) for x=n/s.
 // The call with negative n gives a lower bound on exp(-x).
 for(let i=0;i<40;i++)a=a*a/s
 return a
}
const pos=n=>step(n),neg=n=>step(-n-m+1n)
function fn(i,lo,hi,old){
 let p=i*s/1000n,u=1999n-i,v=i+1n,y=2000n-i
 let a=u*(v-u),b=v*v,c=y*(i-y),d=i*i
 if(a*d>c*b){a=c;b=d}
 const div=(a,b)=>old?up(a,b):a/b
 let t=lo*s/4000n,z=hi*s/4000n
 let shift=old?div(a*42n*s,b*100n):a*(422n*i+97n*(i-y))*s/(b*1000n*i)
 let g=s+shift+div(shift**2n,2n*s)+(old?0n:shift**3n/(6n*s*s))
 let top=old?2n*z*v+(2n*v-u)*s:4n*z*v*v+(2n*v-u)*(v-u)*s
 g+=div(g*a*s*(old?v:2n*v*v),b*top)
 let A=div(g*g*pw(2n*lo,2n*u,v,old),s*s)
 A=old?up(A*s,pos(2n*z)):A*neg(2n*z)/s
 if(A<=0n||A>=s)throw Error('A')
 let R=root((s-A)*s)+BigInt(!old)
 let x=div((s-R)*s,s+R)
 let first=s+div(p*x,s)+div(p*(p-s)*x*x,2n*s*s*(s+x))
 let second=s
 if(old){
 let r=div((p-s)*A,s)
 second+=up(p*r,2n*s)-(p*(2n*s-p)*r*r)/(8n*s**3n)
 }else{
 let t1=(p-s)*p*A/(2n*s*s)
 let t2=t1*(p+s)*(p+2n*s)*A/(12n*s**3n)
 let t3=t2*(p+3n*s)*(p+4n*s)*A/(30n*s**3n)
 second+=t1+t2+t3
 }
 let f=old?s-neg(p*t/s):s-up(s*s,pos(p*t/s))
 return div(f*(first>second?first:second),s)
}
let result=[]
for(let [a,b,_,T,start,h] of groups){
 let worst=s,calls=0
 const lo=BigInt(h)*2n*314159n*4n/100000n
 if(!(lo*BigInt(T)>=4000n*BigInt(start)))throw Error('mesh')
 for(let i=BigInt(a);i<BigInt(b);i++){
  let ref=fn(i,7530n,7540n,true)
  let stack=[[lo,7540n]]
  while(stack.length){
   let [l,r]=stack.pop(),gap=fn(i,l,r,false)-ref
   if(gap<=0n){
    if(r-l<=1n)throw Error(String([i,l,r,gap]))
    let mid=(l+r)>>1n
    stack.push([l,mid],[mid,r])
   }else{calls++;if(gap<worst)worst=gap}
  }
 }
 result.push([a,b,calls,Number(worst/(10n**13n))])
}
return result
}
function print(groups){
 for(const row of groups)console.log(row.join(' '))
}
console.log('Directed grid')
print(columns(blocks))
console.log('Adaptive comparison')
print(independent(blocks))
