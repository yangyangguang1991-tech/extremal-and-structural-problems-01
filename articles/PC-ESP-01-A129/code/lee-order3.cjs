const B=10n**27n
function gh(x) {
 const v=x*x+x*B+B*B, w=v*v-x*x*x*B,
       b=(x*x+B*B)*(x+B),f=b+2n*x*x*B
 return [v**9n,x**3n*w*w*b*b*B,
         (x+B)**4n*f*f,16n*x**3n*v**3n*B]
}
function gp(y) {
 return [y**3n,(y+B)*B*B,(2n*y+B)**4n,16n*y**3n*(y+B)]
}
const cmp=(a,b,i=0)=>a[i]*b[i+1]-a[i+1]*b[i]
function verify(j,sign){
 const x=j*10n**9n, a=gh(x)
 let l=0n,r=10n*B
 if(cmp(a,gp(l))<=0n||cmp(a,gp(r))>=0n)throw "X range"
 while(r-l>1n){let h=(l+r)/2n;if(cmp(a,gp(h))>0n)l=h;else r=h}
 let c=cmp(a,gp(sign===1n?l:r),2)
 if(sign*c<=0n)throw "endpoint sign"
 console.log([x,l,r,sign].map(String))
 return a
}
let l=verify(11626363254958998887n,-1n),r=verify(11626363254958998888n,1n)
let k=1036425091174407n
if(cmp(l,[0n,0n,k**6n,10n**90n],2)<=0n ||
   cmp(r,[0n,0n,(k+1n)**6n,10n**90n],2)>=0n)throw "final bracket"
console.log("OK")
