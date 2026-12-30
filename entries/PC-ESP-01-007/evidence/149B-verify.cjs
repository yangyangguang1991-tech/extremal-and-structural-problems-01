// Node.js certificate for 149B. See the accompanying proof for analytic bounds.
'use strict'
const data=require('./149B-kernels.json')
const assert=(ok,why)=>{if(!ok)throw Error(why||"failed exact check")}
const abs=x=>x<0n?-x:x, gcd=(a,b)=>b?gcd(b,a%b):a
const D=10n**24n,A=10n**16n,L=1000000n,pp=3141592653589793238n
const ceil=(n,d)=>(n+d-1n)/d
const cs=data.cs.map(BigInt)
assert(data.den===16&&cs.length===8&&cs.every(x=>x>=1n&&x<=9000n))
// Signed fixed-point approximations for exp(-x), cos(1/64), sin(1/64).
function decay(x){
 assert(x>=0n&&x<=8n*D)
 let t=D
 for(let j=76n;j>0n;j--)t=D-x*t/(D*j)
 return t
}
function rotation(){
 let s=D,c=D
 for(let j=24n;j>=2n;j-=2n){
    s=D-s/(4096n*j*(j+1n));c=D-c/(4096n*j*(j-1n))
 }
 return [c,s/64n]
}
const [co,si]=rotation(),table=[]
let C=D,S=0n
for(let i=0;i<=524288;i++){
 let step=1
 while(i>512*step*step&&step<32)step*=2
 if(i%step===0){
   let k=BigInt(i),u=k*(D/64n)
   table[i]={C,S,u,dc:cs.map(c=>(D*4096n*c)/(k*k+4096n*c*c)),du:cs.map(c=>(D*64n*k)/(k*k+4096n*c*c))}
 }
 ;[C,S]=[(C*co-S*si)/D,(S*co+C*si)/D]
}
// Square roots and rational powers are suggested by doubles, then certified by BigInt.
function normUp(x,y){
 const z=x*x+y*y
 let b=BigInt(Math.ceil(Math.sqrt(Number(z))/1e8))+1024n
 assert(b*b*(D/A)**2n>=z,'root enclosure')
 return b+100000n // also covers the kernel evaluation error 1e-11
}
function params(p){
 let g=gcd(p,100n),r=p/g,s=(p-100n)/g
 assert(r>s&&r<=2n*s&&r<=25n)
 return {r,s,ex:Number(r)/Number(s),fac:A**(r-s)}
}
function powerUp(b,{r,s,ex,fac}){
 let u=BigInt(Math.ceil(Number(A)*(Number(b)/Number(A))**ex))+1024n
 assert(u>=0n&&u**s*fac>=b**r,'power enclosure')
 return u
}
function full(row){
 let z=row.map(x=>{assert(Number.isSafeInteger(x));return BigInt(x)})
 z.push(L-z.reduce((x,y)=>x+y))
 assert(z.reduce((a,b)=>a+abs(b),0n)<10n*L)
 return z
}
function node(id,Y,E,a,b){
 const {u,C,S,dc,du}=table[id],R=E*C/D,I=-(E*S/D),d=Y*Y+u*u
 let re=d?D*((D-R)*Y-I*u)/d:D
 let im=d?D*(-(D-R)*u-I*Y)/d:0n
 let ar=0n,ai=0n,br=0n,bi=0n
 for(let j=0;j<8;j++){
   ar+=a[j]*dc[j];ai+=a[j]*du[j];br+=b[j]*dc[j];bi+=b[j]*du[j]
 }
 re+=(ar+(R*br+I*bi)/D)/L
 im+=(ai+(I*br-R*bi)/D)/L
 return normUp(re,im)
}
function chord(l,step,Eup,a,b){
 let M=l?ceil(D*(l*l+2n*l+4n),l**3n):ceil(D,3n)
 for(let j=0;j<8;j++){
   let t=l>cs[j]?l:cs[j]
   M+=ceil(2n*D*abs(a[j]),L*t**3n)
   M+=ceil(Eup*abs(b[j])*(t*t+2n*t+2n),L*t**3n)
 }
 return ceil(A*M*BigInt(step*step),D*8n*4096n)
}
function checkRow(row,i,P,Q){
 assert(row.length===14)
 let a=full(row.slice(0,7)),b=full(row.slice(7))
 let Y=BigInt(i)*(D/16n),E=decay(Y),Eup=E+1000000n,orders=[params(P),params(Q)]
 let total=[0n,0n],start=0
 for(let step=1;step<=32;step*=2){
   let end=512*step*step
   let h=chord(BigInt(start/64),step,Eup,a,b)
   for(let j=start;j<=end;j+=step){
     let z=node(j,Y,E,a,b)+h
     const m=BigInt((j===start||j===end)?step:2*step)
     total[0]+=m*powerUp(z,orders[0]);total[1]+=m*powerUp(z,orders[1])
   }
   start=end
 }
 const T=8192n
 let tail=0n
 for(let j=0;j<8;j++){
   let c=cs[j]*D
   tail+=abs(a[j])*(c+Y)*D+abs(b[j])*abs(c-Y)*Eup
 }
 const V=ceil(tail*A,L*D*D*T*T)
 let minMargin=Infinity
 for(let j=0;j<2;j++){
    const o=orders[j],{r,s}=o,p=j?Q:P
    const I=ceil((ceil(total[j],128n)+ceil(T*s*powerUp(V,o),2n*r-s))*10n**18n,pp)
    const bound=i?A*(D-decay(Y*p/100n)-1000000n)/(2n*Y):A*p/200n
    assert(bound>0n)
    const lhs=I**s*1600n**r, rhs=bound**(r-s)*A**(2n*s-r)*1599n**r
    assert(lhs<rhs,'grid point: '+p+' '+i)
    minMargin=Math.min(minMargin,Number((rhs-lhs)*1000000n/rhs)/1e6)
 }
 return minMargin
}
let start=210,rows=0
for(let g of data.gr){
 assert(g.p===start&&Number.isSafeInteger(g.q)&&g.p<g.q&&g.q<=420)
 assert((g.rows.length-1)*g.p>=4800)
 let smallest=Infinity
 for(let i=0;i<g.rows.length;i++){
    let r=checkRow(g.rows[i],i,BigInt(g.p),BigInt(g.q))
    smallest=Math.min(smallest,r);rows++
 }
 console.log({from:g.p/100,to:g.q/100,rows:g.rows.length,integerTestSlack:smallest})
 start=g.q
}
assert(start===420)
console.log('Verified all',rows,'kernels and',2*rows,'endpoint inequalities.')
