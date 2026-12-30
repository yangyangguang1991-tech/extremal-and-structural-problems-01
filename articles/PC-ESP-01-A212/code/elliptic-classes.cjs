"use strict"
const B=10n**62n
const exact=t=>[t,t], I=n=>exact(BigInt(n)*B)
const dec=s=>exact(BigInt(s.replace(".","").padEnd(63,"0")))
const zero=I(0),one=I(1)
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]]
const neg=a=>[-a[1],-a[0]], minus=(a,b)=>plus(a,neg(b))
const mul=(a,b)=> {
  const u=a[0]*b[0],v=a[0]*b[1],w=a[1]*b[0],z=a[1]*b[1]
  const l=u<v?u:v,h=u>v?u:v,r=w<z?w:z,s=w>z?w:z
  return [(l<r?l:r)/B-1n,(h>s?h:s)/B+1n]
}
function check(ok) { if(!ok) throw Error("interval") }
function inv(a) {
  check(a[0]>0n)
  return [B*B/a[1],B*B/a[0]+1n]
}
const div=(a,b)=>mul(a,inv(b))
const sq=x=>mul(x,x), span=(a,b)=>[a[0],b[1]]
function root(x) {
  check(x>0n)
  let t=1n<<BigInt(x.toString(2).length)
  for(;;){
    let u=(t+x/t)/2n
    if(u>=t) return t
    t=u
  }
}
const sqrt=a=>[root(a[0]*B),root(a[1]*B)+1n]
const widen=(a,e)=>[a[0]-e,a[1]+e]
function series(x,alternating=false) {
  check(x[0]>=-10n && x[1]*2n<=B)
  let r=x,u=zero,z=alternating?neg(sq(x)):sq(x)
  for(let i=0;i<90;i++){
    u=plus(u,div(r,I(2*i+1)))
    r=mul(r,z)
  }
  return widen(u,10n**9n)
}
const pi=minus(mul(I(16),series(inv(I(5)),true)),
               mul(I(4),series(inv(I(239)),true)))
const log2=mul(I(2),series(inv(I(3))))
function atanh(x){
  let z=div(plus(one,x),minus(one,x)),e=0
  while(z[0]>=2n*B){z=div(z,I(2));e++}
  return plus(div(mul(I(e),log2),I(2)),series(div(minus(z,one),plus(z,one))))
}

// On each panel use w=(t^2-X)/D. moments[k] integrates w^k.
const N=90
const cells=[]
for(const [i,j] of [[0,1],[1,2],[2,4],[4,8],[8,16]]){
  const l=div(I(i),I(16)),r=div(I(j),I(16))
  const X=div(plus(sq(r),sq(l)),I(2)),D=div(minus(sq(r),sq(l)),I(2))
  const moments=[minus(r,l)]
  for(let k=1;k<=N;k++){
    const a=minus(r,k%2?neg(l):l)
    const b=mul(I(2*k),mul(div(X,D),moments[k-1]))
    moments.push(div(minus(a,b),I(2*k+1)))
  }
  cells.push({l,r,X,D,moments})
}
// Integrate (u+v t^2)/sqrt((a+b t^2)(c+d t^2))/(e+f t^2)
function integrate(a,b,c,d,e=one,f=zero,u=one,v=zero){
  let sum=zero
  for(const {l,r,X,D,moments} of cells){
    const A=plus(a,mul(b,X)),C=plus(c,mul(d,X)),E=plus(e,mul(f,X))
    const pre=inv(mul(E,sqrt(mul(A,C))))
    const powers=[div(mul(b,D),A),div(mul(d,D),C),div(mul(f,D),E)]
    for(const h of powers) check(h[0]>=-1000n && 5n*h[1]<3n*B+10000n)
    // Compute coefficient magnitudes by recurrence, then alternate signs.
    const sums=[zero]
    let r1=one,r2=one,r3=one
    for(let k=1;k<N;k++) {
      r1=mul(r1,powers[0]);r2=mul(r2,powers[1]);r3=mul(r3,powers[2])
      sums.push(plus(div(plus(r1,r2),I(2)),r3))
    }
    const coef=[one]
    const u0=plus(u,mul(v,X)),v0=mul(v,D)
    let total=zero
    for(let k=0;k<N;k++) {
      if(k>0){
        let h=zero
        for(let j=1;j<=k;j++)h=plus(h,mul(sums[j],coef[k-j]))
        coef.push(div(h,I(k)))
      }
      const integral=plus(mul(u0,moments[k]),mul(v0,moments[k+1]))
      const term=mul(coef[k],integral)
      total=k%2?minus(total,term):plus(total,term)
    }
    check(u[0]>=0n && v[0]>=0n && u[1]+v[1]<=3n*B)
    // The omitted dimensionless integral on one panel is below 10^(-16).
    sum=plus(sum,mul(pre,widen(total,10n**46n)))
  }
  return sum
}

const quarter=div(one,I(4))
function profile(p,q){
  const pp=sq(p),qq=sq(q),gap=minus(qq,pp)
  const A=minus(quarter,pp),C=minus(quarter,qq),R=sqrt(mul(A,C))
  const twice=(a,b,e,f,weight)=>plus(
    integrate(one,one,a,b,e,f,one,weight),
    integrate(one,one,b,a,f,e,one,weight))
  const K=plus(integrate(one,one,qq,gap),integrate(one,one,gap,qq))
  const M=mul(R,div(twice(qq,gap,quarter,A,one),K))
  const J=minus(mul(R,twice(pp,qq,A,C,one)),
                mul(M,plus(integrate(one,one,pp,qq),integrate(one,one,qq,pp))))
  function slope(y){
    const V=sq(y)
    return mul(y,minus(mul(M,integrate(pp,V,qq,V)),
                       mul(R,integrate(pp,V,qq,V,quarter,V))))
  }
  function height(y){
    const T=sqrt(minus(one,div(gap,plus(qq,sq(y)))))
    return minus(mul(M,atanh(T)),atanh(mul(T,sqrt(div(C,A)))))
  }
  return {M,J,slope,height}
}
const records=[[3,"0.433090511260","0.434332015352051","0.5364683252147"],[3,"0.433090511460","0.434332015540908","0.5364683250980"],[4,"0.330934635687","0.335228772581298","0.3344416792877"],[4,"0.330934635887","0.335228772760333","0.3344416792173"],[5,"0.266394125369","0.271654500013609","0.2501936869383"],[5,"0.266394125569","0.271654500189455","0.2501936868805"]]
for(const [m,p0,q0,y0] of records) {
  const p=dec(p0),q=dec(q0),y=dec(y0),target=div(pi,I(m))
  const dq=exact(B/10n**14n),dy=exact(B/10n**11n)
  const qa=minus(q,dq),qb=plus(q,dq),ya=minus(y,dy),yb=plus(y,dy)
  check(profile(p,qa).J[1]<target[0])
  check(profile(p,qb).J[0]>target[1])
  const G=profile(p,span(qa,qb))
  check(G.slope(ya)[1]<target[0])
  check(G.slope(yb)[0]>target[1])
  const F=G.height(span(ya,yb))
  check(F[0]>0n || F[1]<0n)
  const k=minus(one,G.M)
  const E=B/10n**12n
  console.log(m,p0,[String(k[0]/E-1n),String(k[1]/E+1n)],
             [String(F[0]/E-1n),String(F[1]/E+1n)])
}
