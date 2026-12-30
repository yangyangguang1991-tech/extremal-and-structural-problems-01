function run(precision,split){
const B=10n**precision
const unit=n=>[n*B,n*B],one=unit(1n),two=unit(2n),four=unit(4n)
const add=([a,b],[x,y])=>[a+x,b+y]
function sub([a,b],[x,y]){if(a<y)throw 'negative';return [a-y,b-x]}
const mul=([a,b],[x,y])=>[a*x/B,(b*y+B-1n)/B]
const div=([a,b],[x,y])=>[a*B/y,(b*B+x-1n)/x]
const sq=a=>mul(a,a)
function isqrt(x){
 if(x<2n)return x
 let y=1n<<BigInt((x.toString(2).length+1)>>1)
 for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z}
}
const rt=([a,b])=>[isqrt(a*B),isqrt(b*B)+1n]
const gap=([a,b],[x,y])=>b<x||a>y
const cache=new Map()
function bounds(d) {
 if(cache.has(d))return cache.get(d)
 function bracket(e){
  let l=e===1n?B:B+B/1000n,r=e===1n?6n*B:3n*B/2n
  function fn(x){return (2n*x+e*B)**4n*B**4n-16n*d**4n*x**3n*(x+e*B)}
  if(fn(l)<=0n||fn(r)>=0n)throw 'range'
  while(r-l>1n){let x=(l+r)/2n;if(fn(x)>0n)l=x;else r=x}
  let A=[l,r]
  return rt(div(mul(sq(A),A),e===1n?add(A,one):sub(A,one)))
 }
 let pair=[bracket(1n),bracket(-1n)]
 cache.set(d,pair)
 return pair
}
function viable(h,d){
 let V=add(one,h),z=rt(V),m=div(sub(mul(four,sq(d)),mul(rt(h),V)),z)
 let r=div(two,add(m,rt(sub(sq(m),four)))), t=sq(r)
 let l=bounds(d[0]),u=bounds(d[1])
 let g=[u[0][0],l[0][1]],j=[l[1][0],u[1][1]]
 let b=mul(sq(t),div(g,j)),e=mul(sub(one,sq(h)),sub(one,t))
 if(gap(mul(g,mul(r,e)),mul(add(one,b),z)))return false
 if(gap(add(add(sq(h),t),div(mul(e,b),add(one,b))),rt(mul(mul(t,h),V))))return false
 return true
}
let count=0,survive=0
const q=1036437086237640n
function check(h,d){
 count++
 if(!viable(h,d))return
 if(h[0]*10000n>978n*B&&h[1]*10000n<979n*B&&
    d[0]*10n**7n>10551505n*B&&d[1]*10n**7n<10551506n*B&&
    d[0]**2n*10n**45n>q**3n*B**2n&&d[1]**2n*10n**45n<(q+1n)**3n*B**2n){
   survive++
   return
 }
 let hh=h[1]-h[0]>split*(d[1]-d[0])
 let [l,u]=hh?h:d,v=(l+u)/2n
 if(v===l)throw 'resolution'
 if(hh){check([l,v],d);check([v,u],d)}
 else{check(h,[l,v]);check(h,[v,u])}
}
check([0n,(B+2n)/3n],[105513n*B/100000n,111n*B/100n])
if(!survive)throw 'empty'
console.log({count,survive,stored:cache.size})

}
run(23n,50n)
run(26n,33n)
run(28n,11n)
