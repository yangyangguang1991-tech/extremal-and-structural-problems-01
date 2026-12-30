'use strict';
// All arrays in the cube tests are absolute values. Coefficients are in Z.
const assert=require('node:assert/strict');
const {sum,range,direct}=require('./206-check.cjs');
const sq=a=>sum(a.map(x=>x*x)),fourth=a=>sum(a.map(x=>x**4n));
const abs=x=>x>=0n?x:-x;
const stats={maps:0,masks:{},interpolations:0,exhaustive:0,trace:0,sharp:0,
              squareTests:0,examples:[]};
const factorial=k=>k?BigInt(k)*factorial(k-1):1n;
// Newton interpolation at 0..8 with all denominators cleared by 8!.
function poly(a,e){
 let f=range(9).map(i=>direct(a.map((x,j)=>x+BigInt(i)*e[j])));
 let coef=range(9).map(()=>0n),b=[1n];
 for(let k=0;k<=8;k++){
  for(let j=0;j<b.length;j++)coef[j]+=b[j]*f[0]*(40320n/factorial(k));
  b=[0n,...b].map((v,i)=>v-BigInt(k)*(b[i]||0n));
  f=f.slice(1).map((x,i)=>x-f[i]);
 }
 assert(coef.every(x=>x>=0n&&x%40320n===0n));
 coef=coef.map(x=>x/40320n);
 for(const k of [1,2,3,5])assert.equal(coef[k],0n);
 stats.interpolations++;return coef;
}
function enumerate(n,a,e,all){
 const N=n*n,vals=a.map((x,i)=>x+e[i]);
 const c=range(9).map(()=>0n),tail=c.slice();
 for(let x=0;x<N;x++)for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++){
  const m=[x,x^i,x^j,x^i^j,x^k,x^k^i,x^k^j,x^k^i^j];
  let t=0,mask=0,term=1n;
  for(let l=0;l<8;l++){
    const y=m[l];term*=vals[y];
    if((y%n)!==Math.floor(y/n)){mask|=1<<l;t++;}
  }
  assert([0,4,6,7,8].includes(t));c[t]+=term;
  if(!m.includes(0))tail[t]+=term;
  if(all){if(!stats.masks[t])stats.masks[t]=new Set();stats.masks[t].add(mask);}
  stats.maps++;
 }
 stats.exhaustive++;return [c,tail];
}
function traceLoss(g){
 const m=g.length,a=g.map((row,i)=>row[i]),b=g.map((row,i)=>row.with(i,0n)).flat();
 const D=sq(g.flatMap(u=>g.map(v=>sum(u.map((x,i)=>x*v[i])))))-fourth(a);
 const L=fourth(b),U2=sq(b),T=sum(a);
 assert(D>=7n*L);assert(U2**3n<=T*T*(D-6n*L));stats.trace++;
 if(L>0n&&D===7n*L&&U2**3n===T*T*(D-6n*L))stats.sharp++;
 return D;
}
function run(g,full=false){
 const n=g.length,b=g.flat().map(abs);
 const a=b.map((x,i)=>i%(n+1)===0?x:0n),e=b.map((x,i)=>x-a[i]);
 const s=a[0],h=a.with(0,0n),T=sum(h),A2=sq(h),U2=sq(e),L=fourth(e);
 const c=poly(a,e),r=poly(h,e);
 const hit=c.map((x,i)=>x-r[i]);
 assert(hit.every(x=>x>=0n));assert.equal(hit[8],0n);
 if(n<=4||(n===8&&full))assert.deepEqual(enumerate(n,a,e,full),[c,r]);
 assert(hit[4]<=14n*(s**4n+6n*s*s*A2+4n*s*T*A2)*L);
 assert(hit[6]<=28n*(s*s+2n*s*T)*U2*L);
 assert(hit[7]**2n<=64n*s*s*U2**5n*L);
 assert(r[4]<=14n*T*T*A2*L);assert(r[6]<=28n*T*T*U2*L);
 assert(r[7]**2n<=64n*T*T*U2**5n*L);assert(r[8]<=U2**4n);
 assert(sum(r)<= (A2+U2)**4n);
 const loss=traceLoss(g);
 assert(4n*sum(c.slice(1))<=13n*(s+T)**2n*sq(b)*loss);
 const v2=sq(g[0].slice(1)),Q=traceLoss(g.slice(1).map(x=>x.slice(1)))+20n*v2*v2;
 assert(Q>=7n*L);
 const diff=U2**3n-(T*T+v2)*(Q-6n*L);
 assert(diff<=0n||diff**2n<=4n*T*T*v2*(Q-6n*L)**2n);stats.squareTests++;
 if(full)stats.examples.push({n,coeff:c.map(String),noOrigin:r.map(String),D:String(loss),L:String(L)});
}
let seed=4211;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return BigInt((seed>>>8)%11-5);}
for(const n of [2,4,8,16]){
 const I=range(n);
 for(let k=0;k<(n===16?2:10);k++){
  const u=I.map(()=>I.map(()=>rand()));
  const g=u.map(x=>u.map(y=>sum(x.map((a,i)=>a*y[i]))));
  run(g,k===0);
 }
 run(I.map(i=>I.map(j=>(i>>1)===(j>>1)?3n:0n)));
 run(I.map(i=>I.map(j=>i===j?BigInt(i):0n)));
 run(I.map(i=>I.map(j=>(i*j)%2===0?0n:1n)));
}
for(const k of Object.keys(stats.masks))stats.masks[k]=stats.masks[k].size;
assert.deepEqual(stats.masks,{'0':1,'4':14,'6':28,'7':8,'8':1});
assert(stats.sharp>0);
console.log(JSON.stringify(stats,null,2));
