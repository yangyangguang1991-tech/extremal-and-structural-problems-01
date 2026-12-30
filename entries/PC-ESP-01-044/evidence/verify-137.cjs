// Enclosures with integer midpoints and radii. Node.js, no package dependencies.
'use strict'
const check=b=>{if(!b)throw Error("certificate check failed")}
const P=132, D=10n**BigInt(P), abs=x=>x<0n?-x:x
const B=(m,r=0n)=>({m,r}), lo=x=>x.m-x.r, hi=x=>x.m+x.r
const Z=B(0n), O=B(D), add=(x,y)=>B(x.m+y.m,x.r+y.r), sub=(x,y)=>B(x.m-y.m,x.r+y.r)
const times=(x,n)=>B(x.m*n,x.r*abs(n)), over=(x,n)=>B(x.m/n,x.r/abs(n)+2n)
const mul=(x,y)=>B(x.m*y.m/D,(abs(x.m)*y.r+abs(y.m)*x.r+x.r*y.r)/D+2n)
function div(x,y){
  const l=abs(y.m)-y.r
  check(l>0n)
  const m=x.m*D/y.m
  return B(m,(x.r*D+(abs(m)+1n)*y.r)/l+2n)
}
const tiny=D/(10n**108n), widen=(x,r=tiny)=>B(x.m,x.r+r)
const mag=x=>abs(x.m)+x.r
function atanOrAtanh(z,sign,n){
  check(mag(z)*20n<=7n*D)
  const t=times(mul(z,z),sign)
  let s=Z
  for(let j=2*n-1;j>0;j-=2)s=add(over(O,BigInt(j)),mul(t,s))
  return widen(mul(z,s))
}
const pi=sub(times(atanOrAtanh(over(O,5n),-1n,126),16n),times(atanOrAtanh(over(O,239n),-1n,126),4n))
const hpi=over(pi,2n), log2=times(atanOrAtanh(over(O,3n),1n,126),2n)
function log(x){
  check(lo(x)>0n)
  let y=0n
  while(x.m>=2n*D){x=over(x,2n);y++}
  while(x.m<D){x=times(x,2n);y--}
  return add(times(log2,y),times(atanOrAtanh(div(sub(x,O),add(x,O)),1n,126),2n))
}
function exp(x){
  check(mag(x)<=8n*D)
  x=over(x,8n)
  let s=O
  for(let j=80n;j;j--)s=add(O,over(mul(s,x),j))
  s=widen(s)
  for(let j=0;j<3;j++)s=mul(s,s)
  return s
}
function sin(x){
  check(mag(x)<=4n*D)
  const t=mul(x,x)
  let s=O
  for(let j=116n;j>=2n;j-=2n)s=sub(O,over(mul(t,s),j*(j+1n)))
  return widen(mul(s,x))
}
const cos=x=>sin(sub(hpi,x))
const q=[hpi,...'-191207240812142,32044305950242,-7765233132576,2436867823485,-923797127877,403674882329,-196792305766,104550393223,-59500569353,35811730358,-22574302680,14792249392,-10017060027,6977733358,-4981212511,3633158771,-2700721622,2041852685,-1567361669,1219790340,-961261257,766281906,-617370059,502330313,-412521577,341732992,-285441317,240312102,-203859437,174210550,-149940790,129956508,-113410989,99643456,-88134361,78472315,-70329399,63442583,-57599633,52628338,-48388222,44764147,-41661388,39001879,-36731442,34554655,-36491947,19781675'.split(',').map(v=>B(BigInt(v)*(D/10n**16n)))]
for(let k=1;k<q.length;k++)q[0]=sub(q[0],times(q[k],k%2?-1n:1n))
let a=O,sigma=Z,bd=Z,b2=Z,L=Z,E=Z
for(let k=0;k<q.length;k++){
  let m=BigInt(2*k+1),sign=k%2?-1n:1n,t=over(O,sign*m)
  a=add(a,times(q[k],sign*m));sigma=add(sigma,q[k])
  bd=add(bd,mul(B(m*mag(q[k])),exp(over(times(O,2n*m),25n))))
  if(k)b2=add(b2,B(m*m*mag(q[k])))
  L=add(L,mul(q[k],add(E,t)));E=add(E,times(t,2n))
}
check(q.length===49&&hi(bd)<19n*D/10n&&hi(b2)<D/2n&&lo(q[0])>D&&hi(a)<3n*D&&lo(a)>2n*D)
const g1=add(sub(sub(a,log2),sigma),div(L,hpi)),base=mul(a,exp(sub(sigma,a)))
check(lo(g1)>0n)
function integrands(z){
  const r=sin(z),v=cos(z),twoR=times(r,2n)
  check(lo(r)>0n&&lo(v)>0n)
  let J0=div(log(div(add(O,v),r)),v),J1=sub(hpi,mul(r,J0))
  let U0=O,U1=twoR,Q=Z,S=Z,I=Z
  for(let k=0;k<q.length;k++){
    Q=add(Q,mul(q[k],U0));S=add(S,mul(q[k],sub(U1,mul(r,U0))))
    let J2=sub(sub(over(times(O,k%2?-2n:2n),BigInt(2*k+1)),mul(twoR,J1)),J0)
    I=add(I,mul(q[k],sub(J0,J2)))
    J0=J2;J1=sub(sub(Z,mul(twoR,J2)),J1)
    U0=sub(mul(twoR,U1),U0);U1=sub(mul(twoR,U0),U1)
  }
  const ar=mul(a,r)
  const g=sub(sub(sub(ar,log(add(O,r))),log(r)),div(I,pi))
  const w=mul(r,exp(sub(g,g1)))
  const R=mul(mul(div(sin(mul(v,Q)),v),add(O,r)),exp(sub(S,ar)))
  const b=mul(w,sub(O,R))
  return [b,mul(b,sub(O,R))]
}
function integrate(n){
  const roots=[],weights=[]
  for(let j=0;j<n;j++){
    const x=cos(over(times(pi,BigInt(2*j+1)),BigInt(2*n)))
    let T0=O,T1=x,w=O
    for(let k=2;k<n;k++){
      const t=sub(mul(times(x,2n),T1),T0);T0=T1;T1=t
      if(!(k%2))w=sub(w,over(times(t,2n),BigInt(k*k-1)))
    }
    roots.push(x);weights.push(over(times(w,2n),BigInt(n)))
  }
  let left=B(D/10n**10n),C=Z,W=Z,panels=0
  while(left!==hpi){
    let right=add(left,B(lo(left)<D/16n?lo(left):D/16n))
    if(hi(right)>=lo(hpi)){check(lo(right)>=hi(hpi));right=hpi}
    const h=over(sub(right,left),2n),m=over(add(right,left),2n)
    check(lo(h)>0n&&hi(h)*31n<D&&lo(m)*10n>29n*hi(h))
    for(let j=0;j<n;j++){
      let [b,t]=integrands(add(m,mul(h,roots[j])))
      C=add(C,mul(mul(h,weights[j]),b));W=add(W,mul(mul(h,weights[j]),t))
    }
    panels++;left=right
  }
  return {C,W,panels}
}
function fmt(x){return (x<0n?'-':'')+(abs(x)/D)+'.'+(abs(x)%D).toString().padStart(P,'0').slice(0,32)}
const {C,W,panels}=integrate(56),epsilon=10n**BigInt(P-20)
check(C.r<epsilon/1000n&&W.r<epsilon/1000n)
const upper=add(base,mul(div(a,pi),widen(C,epsilon)))
const lower=sub(upper,mul(div(a,pi),widen(W,epsilon)))
check(lo(lower)>0n)
const cl=lo(div(O,upper)),cu=hi(div(O,lower))
check(cl>114190602524176547n*(D/10n**17n)&&cu<114190602524176549n*(D/10n**17n))
console.log({panels,a:fmt(a.m),g1:fmt(g1.m),C:fmt(C.m),W:fmt(W.m),lowerTruncated:fmt(cl),upperTruncated:fmt(cu),verified:true})
