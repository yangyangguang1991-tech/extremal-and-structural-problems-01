'use strict';
// A complete exact Bernstein subdivision for the scalar inequalities for five equal amplitudes.
// No file inputs or libraries. BigInt for all coefficients, intervals and comparisons.
const assert=require('node:assert/strict');
const axes=[0,1,2],steps=[9,3,1],N=27,grid=1n<<25n;
const array=f=>Array.from({length:N},(_,k)=>f(k));
const sum=xs=>xs.reduce((a,b)=>a+b,0n);
const min=xs=>xs.reduce((a,b)=>a<b?a:b);
const big=x=>BigInt(x);
function w8(r,j){
 const [a,b,c]=r,V=[b*c,a*c,a*b],h=sum(r),R=sum(V),Q=a*b*c;
 let total=44n*Q*Q-6n-12n*h-40n*R-80n*Q;
 for(const i of axes){
  const x=r[i],v=V[i],f=i===j?2n:1n,l=i===j?4n:3n;
  total+=f*(4n*(x*x+4n*Q*x+2n*R*x)+3n*x*x*(1n+2n*(h-x)+4n*v));
  total+=l*(4n*(4n*Q*v+v*v)+3n*(v*v+2n*Q*v));
  for(let k=0;k<i;k++)total+=8n*(i===j||k===j?4n:3n)*v*V[k];
 }
 return total;
}
// All scalar polynomials returned here are multiplied by 192.
// T=24t, E=24E0, m=96 times the coefficient of the F bound.
function forms(r,j,T,cap,large){
 const [a,b,c]=r,z=b+c,h=a+z,R=a*z+b*c,S=sum(r.map(x=>x*x)),W=24n*w8(r,j);
 if(large){
  const w=W-192n*(2n*a*b+b*c+4n*a*b*c*c);
  return [w+192n*(2n+4n*z-2n*a),w+192n*(2n+h)];
 }
 const E=T<=3n?96n-11n*T:72n-3n*T;
 const m=T<=2n?13n*E:96n*(24n/T-2n);
 assert.equal(m,({0:1248n,2:962n,3:576n,6:192n,8:96n})[T]);
 const d=E+24n,cost=r.map(x=>x*(2n+2n*h-x));
 const half=W+8n*E*(1n+h)+4n*d*S-192n*(h+2n*R);
 const unit=W+8n*E*(1n+z)**2n+192n*(b*b+c*c-2n*a*(1n+z));
 const base=half+4n*d*sum(cost);
 assert.equal(unit,base-8n*d*cost[0]);
 let vertices=[unit,half];
 if(cap){
  assert(T===6n||T===8n);
  const p=T===6n?36n:16n;
  assert(2n*p<=d);
  const [v,w]=axes.filter(i=>i!==j);
  vertices=[base-8n*d*cost[v],base-8n*((d-p)*cost[v]+p*(cost[w]+cost[j]))];
 }
 const bounds=[4n*b*c,2n*b*b,2n*a*z-a*a];
 const out=vertices.flatMap(x=>bounds.map(f=>x-m*f));
 // The extra form is only used when the cap is absent and a >= 2(b+c).
 out.push(unit+2n*(48n-T)*a*(a-2n*z));
 return out;
}
// Optional exact interpolation-grid export for 205-cross.py.
if(process.argv.includes('--grid')){
 const out=[];
 const tests=[[0n,false,false],[2n,false,false],[3n,false,false],[6n,false,false],
              [6n,true,false],[8n,true,false],[8n,false,true]];
 for(const j of axes)for(const [T,cap,large] of tests)
 for(const a of axes)for(const b of axes)for(const c of axes){
   const r=[a,b,c];
   out.push([j,Number(T),cap,large,r,forms(r.map(big),j,T,cap,large).map(String)]);
 }
 console.log(JSON.stringify(out));
 return;
}
function transform(vals,step,fn){
 const result=new Array(N);
 for(let i=0;i<N;i++)if(Math.floor(i/step)%3===0){
  const triple=fn(vals[i],vals[i+step],vals[i+2*step]);
  for(let k=0;k<3;k++)result[i+k*step]=triple[k];
 }
 return result;
}
// Sample on {0,1,2}^3. All coordinate degrees are at most two.
// Convert to Bernstein coordinates on [0,L] (factor 4 per axis),
// or to the power basis for the unbounded b>=1 case (factor 2).
function initial(j,T,cap,large){
 const all=array(k=>forms(steps.map((s,i)=>big(Math.floor(k/s)%3)+(large&&i<2?1n:0n)),j,T,cap,large));
 return all[0].map((_,l)=>{
  let p=all.map(row=>row[l]);
  for(const i of axes){
   const L=i===0?4n:1n;
   p=transform(p,steps[i],(x,y,z)=>{
    const A=2n*x,B=-3n*x+4n*y-z,C=x-2n*y+z;
    if(large)return [A,B,C];
    return [2n*A,2n*A+L*B,2n*(A+L*B+L*L*C)];
   });
  }
  return p;
 });
}
function split(polys,i,right){
 return polys.map(p=>transform(p,steps[i],(x,y,z)=>{
  const mid=x+2n*y+z;
  return right?[mid,2n*(y+z),4n*z]:[4n*x,2n*(x+y),mid];
 }));
}
const stats={shiftedCoefficients:0,cases:0,nodes:0,empty:0,leaves:0,withPauli:0,withCut:0,maxDepth:0};
const cases=[];
for(const j of axes){
 for(const p of initial(j,0n,false,true)){
  assert(p[0]>0n&&min(p)>=0n,'shifted '+j+' '+String(p));stats.shiftedCoefficients+=N;
 }
 for(const [tick,cap] of [[0,false],[2,false],[3,false],[6,false],[6,true],[8,true]]){
  const T=big(tick),[v,w]=axes.filter(i=>i!==j),start={...stats};
  stats.cases++;
  function visit(lo,hi,polys,scale,depth){
   stats.nodes++;
   if(hi[0]<lo[1]||hi[1]<lo[2]||hi[0]<lo[2]){stats.empty++;return;}
   stats.maxDepth=Math.max(stats.maxDepth,depth);
   const cut=!cap&&lo[0]>=2n*(hi[1]+hi[2]);
   // 192 times the monotone lower bound on the Pauli term, multiplied by scale.
   const x=lo[v],y=hi[w],z=lo[j];
   let num=0n,den=1n;
   if(T>0n&&x>y){
    num=scale*T*(grid+z)**2n*(x-y)**4n*(grid*(x+y)+2n*x*y)**4n;
    den=8n*grid**2n*(x*y)**6n;
   }
   const lows=polys.map(min);
   function cert(bonus){
    const ok=i=>lows[i]*den+bonus>0n;
    // Each vertex may use either F bound. The second bound is a maximum.
    if((ok(0)||(ok(1)&&ok(2)))&&(ok(3)||(ok(4)&&ok(5))))return 1;
    return cut&&ok(6)?2:0;
   }
   const plain=cert(0n),pass=plain||cert(num);
   if(pass){
    stats.leaves++;
    if(!plain)stats.withPauli++;
    if(pass===2)stats.withCut++;
    return;
   }
   const widths=axes.map(i=>hi[i]-lo[i]);
   let i=0;for(const k of axes)if(widths[k]>widths[i])i=k;
   assert(widths[i]>=2n,'unresolved '+[j,tick,cap,lo,hi,lows].join(' / '));
   const mid=(lo[i]+hi[i])/2n;
   visit(lo,hi.with(i,mid),split(polys,i,false),4n*scale,depth+1);
   visit(lo.with(i,mid),hi,split(polys,i,true),4n*scale,depth+1);
  }
  visit([0n,0n,0n],[4n*grid,grid,grid],initial(j,T,cap,false),64n,0);
  const counts={};
  for(const k of ['leaves','empty','withPauli','withCut'])counts[k]=stats[k]-start[k];
  cases.push({lowPosition:j+1,times24:tick,cap,...counts});
 }
}
assert.equal(stats.cases,18);
assert.equal(stats.nodes,2*(stats.leaves+stats.empty)-stats.cases);
console.log(JSON.stringify({method:'integer Bernstein subdivision and monotone Pauli lower bound',...stats,details:cases},null,2));
