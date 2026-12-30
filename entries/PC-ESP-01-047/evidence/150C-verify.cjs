'use strict';
// Execute with node 150C-verify.cjs. No dependencies. Exact integer checks.
const assert = require('node:assert/strict');

function orbits(k,topOnly){
  const n=2*k+1, N=(1<<n)-1, ids=new Int32Array(N+1).fill(-1), reps=[];
  for(let v=0; v<=N; v++){
    if(ids[v]>=0) continue;
    let wt=0;
    for(let x=v; x; x&=x-1) wt++;
    if(topOnly?wt!==k:wt>k) continue;
    for(let x=v,j=0;j<n;j++){
      ids[x]=reps.length;
      x=(x>>1)|((x&1)<<(n-1));
    }
    reps.push(v);
  }
  return {n,N,ids,reps};
}

for(const k of [5,6]){
  const {N,ids,reps}=orbits(k,true), colors=[];
  let arcs=0;
  for(const x of reps){
    let zero=0,one=0;
    for(let q=N^x;q;q&=q-1){
      const j=ids[N^x^(q&-q)];
      if(j>=colors.length) continue;
      if(colors[j]) one++;
      else zero++;
    }
    colors.push(zero>one?1:0);
    arcs+=2*Math.max(zero,one);
  }
  assert.deepEqual([reps.length,colors.filter(x=>x).length,arcs],
                   k===5?[42,17,164]:[132,68,628]);
  assert(5*arcs>=3*(k+1)*reps.length);
  console.log('cut',k,reps.length,arcs,(k+1)*reps.length);
}

function binom(n,k){
  let x=1n;
  for(let i=1;i<=k;i++) x=x*BigInt(n+1-i)/BigInt(i);
  return x;
}
for(let k=5;k<=22;k++){
  const b=j=>binom(2*k,k-j),m=b(0);
  assert(2n*(b(2)+b(4))>=m && 2n*(b(2)-b(4))<=m);
  assert(2n*(b(3)-b(5))<=m);
  if(k<7){
    assert(2n*(2n*b(1)+5n*b(3))>=5n*m);
  }else if(k<10){
    const c=m/BigInt(k+1);
    const t=c-6n*BigInt(k),u=2n*BigInt(k+1)*c+t;
    const h=m-2n*(b(3)+b(5));
    assert(h<=0n || 4n*b(1)*b(1)*t>=h*h*u);
  }else{
    assert(2n*(b(3)+b(5))>=m);
  }
}
console.log('binomial checks passed');

// Each row encodes u=(p+iq)^2/(p^2+q^2), followed by epsilon.
const data=[
  [805386903532n,-592749471210n,1n],
  [998241200330n,59283268835n,1n],
  [-671857668768n,-740680277122n,1n],
  [-684507402934n,-729005908981n,1n],
  [-631050432292n,-775741807501n,-1n],
  [-680456361690n,-732788605148n,1n],
  [-829989061957n,-557779667101n,-1n],
  [-249813061705n,-968294084564n,-1n],
  [-995620679837n,-93485089085n,1n],
  [-677383379350n,-735630177046n,1n],
  [-516550810057n,-856256539029n,-1n],
  [-553331806482n,-832960930618n,-1n],
  [-856392928848n,-516324656993n,1n],
  [-545040130832n,-838409956872n,-1n],
  [-772841153144n,634599520963n,1n],
  [644132485671n,-764913943463n,-1n],
  [-572370668870n,-819995010605n,-1n],
  [-766951321393n,-641705283299n,-1n],
  [-142345268686n,-989817066171n,-1n],
  [-628653765108n,-777685311431n,-1n],
  [-152576813215n,-988291614894n,-1n],
  [-832754658280n,-553642194123n,1n],
  [501671599039n,-865058152217n,-1n],
  [-412887022568n,-910782249824n,1n],
  [80355515009n,-996766267090n,-1n],
  [-599483062242n,-800387442483n,-1n],
  [271442403574n,962454685449n,-1n],
  [576852165240n,-816848565805n,-1n],
  [-36603235858n,-999329877030n,-1n],
  [-581013472552n,-813893939474n,1n]
];
const I=[9,15,1,23,8,14];
const {N,ids,reps}=orbits(4,false);
assert.equal(data.length,reps.length);
const V=data.map(([p,q,s])=>[p*p-q*q,2n*p*q,p*p+q*q,s]);
const P=V.reduce((d,v)=>d*v[2],1n), D=P*P;
const F=[-35n*D,0n,0n,-35n*D,0n,0n], J=F.map(()=>I.map(()=>0n));
let internal=0,boundary=0;
for(let z=0;z<=N;z+=2){
  const a=ids[z];
  if(a<0) continue;
  const top=ids[z+1]<0;
  if(top) boundary++; else internal++;
  const b=ids[top?N^(z+1):z+1], [x,y,d,s]=V[a],[X,Y,e,t]=V[b];
  const off=top?4:(s===t?2:0);
  const fac=(top?t:1n)*(D/(d*e));
  const re=(x*X+y*Y)*fac,im=(x*Y-y*X)*fac;
  F[off]+=re;
  F[off+1]+=im;
  I.forEach((h,j)=>{
    const diff=(b===h?1n:0n)-(a===h?1n:0n);
    J[off][j]-=diff*im;
    J[off+1][j]+=diff*re;
  });
}
assert.deepEqual([internal,boundary],[93,70]);
const abs=x=>x<0n?-x:x;
const minor=(A,i,j)=>A.filter((_,r)=>r!==i).map(a=>a.filter((_,s)=>s!==j));
const det=A=>A.length?A[0].reduce((x,y,j)=>
  x+(j%2?-y:y)*det(minor(A,0,j)),0n):1n;
const T=abs(det(J));
assert(T>0n);
for(let j=0;j<6;j++){
  assert(10n**9n*abs(F[j])<D);
  const cofs=J.reduce((v,_,i)=>v+abs(det(minor(J,i,j))),0n);
  assert(D*cofs<100n*T);
}
console.log('n=9 exact rational residual and inverse bounds passed');
