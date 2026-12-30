"use strict"
const B=10n**220n
const exact=t=>[t,t], I=n=>exact(BigInt(n)*B)
const dec=s=>exact(BigInt(s.replace(".","").padEnd(221,"0")))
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
  for(let i=0;i<120;i++){
    u=plus(u,div(r,I(2*i+1)))
    r=mul(r,z)
  }
  return widen(u,10n**150n)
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
const N=300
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
    // P(z) H'(z) = Q(z) H(z) for H(z)=prod (1-c_i*z)^(-alpha_i).
    // Each coefficient is nondecreasing in every nonnegative c_i.
    function recurrence(bound) {
      const [x1,x2,x3]=powers.map(v=>exact(v[bound]<0n?0n:v[bound]))
      const p12=plus(x1,x2),s12=mul(x1,x2)
      const P=[one,neg(plus(p12,x3)),plus(s12,mul(p12,x3)),neg(mul(s12,x3))]
      const Q=[plus(div(p12,I(2)),x3),
               neg(plus(s12,div(mul(I(3),mul(p12,x3)),I(2)))),
               mul(I(2),mul(s12,x3))]
      const coef=[one]
      for(let k=0;k<N;k++) {
        if(k>0){
          let h=zero
          for(let j=1;j<=3 && j<=k;j++){
            const beta=minus(Q[j-1],mul(I(k-j),P[j]))
            h=plus(h,mul(beta,coef[k-j]))
          }
          coef.push(div(h,I(k)))
        }
      }
      return coef
    }
    const lo=recurrence(0),hi=recurrence(1)
    const coef=lo.map((v,i)=>span(v,hi[i]))
    const u0=plus(u,mul(v,X)),v0=mul(v,D)
    let total=zero
    for(let k=0;k<N;k++) {
      const integral=plus(mul(u0,moments[k]),mul(v0,moments[k+1]))
      const term=mul(coef[k],integral)
      total=k%2?minus(total,term):plus(total,term)
    }
    check(u[0]>=0n && v[0]>=0n && u[1]+v[1]<=3n*B)
    // The omitted dimensionless integral on one panel is below 10^(-58).
    sum=plus(sum,mul(pre,widen(total,10n**162n)))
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
const records=[[3,"0.433090511359964603935516076372588766588070807528274886527277328","0.43433201544644639614269029602899874042662030097939123939503449","0.536468325156427957129695664521762274586692844961992936232156243"],[3,"0.433090511359964603935516076372588766588071007528274886527277328","0.434332015446446396142690296028998740426620489836949872386164873","0.536468325156427957129695664521762274586692728327604300581341283"],[4,"0.330934635786598465895098125847651856619323423416362168121926905","0.335228772670456932301344820033453544870781478115186394914190861","0.334441679252639765660106787535683919399440355108894929142466707"],[4,"0.330934635786598465895098125847651856619323623416362168121926905","0.335228772670456932301344820033453544870781657150371957801245168","0.334441679252639765660106787535683919399440284758777335846039679"],[5,"0.266394125469075949277689366679206942680511236349557449257830408","0.271654500101599570109456028213063772362716877908697694865346322","0.250193686909381755077397315146140674480340011044775289329666282"],[5,"0.266394125469075949277689366679206942680511436349557449257830408","0.271654500101599570109456028213063772362717053754803812009158616","0.250193686909381755077397315146140674480339953268187656871526166"]]
const lower=[2891469199614956297698090477549236057828n,1665722746712944548969742929659458021237n,1076461014009217832374783284039038740969n]
const signs=new Map()
for(const [m,p0,q0,y0] of records) {
  const p=dec(p0),q=dec(q0),y=dec(y0),target=div(pi,I(m))
  const dq=exact(B/10n**52n),dy=exact(B/10n**49n)
  const qa=minus(q,dq),qb=plus(q,dq),ya=minus(y,dy),yb=plus(y,dy)
  check(profile(p,qa).J[1]<target[0])
  check(profile(p,qb).J[0]>target[1])
  const G=profile(p,span(qa,qb))
  check(G.slope(ya)[1]<target[0])
  check(G.slope(yb)[0]>target[1])
  const F=G.height(span(ya,yb))
  check(F[0]>0n || F[1]<0n)
  const k=minus(one,G.M)
  const E=B/10n**45n
  const cut=lower[m-3]*(B/10n**40n)
  check(k[0]>cut && k[1]<cut+B/10n**40n)
  check(p[0]>0n && p[1]<qa[0] && qb[1]*2n<B && ya[0]>0n)
  signs.set(m,(signs.get(m)||0)|(F[0]>0n?1:2))
  console.log(m,p0,[String(k[0]/E-1n),String(k[1]/E+1n)],
             [String(F[0]/E-1n),String(F[1]/E+1n)])
}


for(const m of [3,4,5]) check(signs.get(m)===3)
