'use strict';
// Independent audit. Vertices are 7-bit subsets, never orbit indices.
// Rebuild the incidence lists using deletion from triples.
const assert = require('node:assert/strict');
const wt = x=>x.toString(2).split('1').length-1;
const all=Array.from({length:128},(_,x)=>x);
const sets=k=>all.filter(x=>wt(x)===k);
const S=sets(1), P=sets(2), T=sets(3);
const swap=(x,k,t=0)=>S.reduce((y,b,i)=>y|((x&b)?S[(7+i*k+t)%7]:0),0);
const orbit=x=>Math.min(...S.map((_,t)=>swap(x,1,t)));
const masks=['0010201110','0010211111','0011102111'];
const helix=x=>[0,1,3,5,7,9,11,13,19,21].indexOf(orbit(x));
const root4=k=>[1,100,-1,-100][k&3];

function graph(id){
 const h=all.map(x=>Number(masks[id][helix(x)]));
 const edges=[...S,...P,...T].flatMap(y=>S.filter(b=>y&b).map(b=>
   ({x:y-b,y,b,a:root4(h[y]-h[y-b])})));
 const W=S.flatMap(b=>[0,1].map(axis=>T.filter(x=>!(x&b))
   .map(x=>[x,127-b-x]).filter(([x,y])=>x<y&&((h[x]+h[y])&1)===axis)
   .map(([x,y])=>[x,y,(h[x]+h[y])&2?-1:1])));
 for(const b of S){
  let list=edges.filter(e=>e.b===b);
  assert.equal(list.reduce((t,e)=>t+e.a,0),1010);
  // Also audit the small cut statement of 159A.
  const parents=new Map();
  for(const {x,y} of list)if(wt(y)===3){
   const m=orbit(y);
   if(!parents.has(m))parents.set(m,[]);
   parents.get(m).push(orbit(x));
  }
  assert.deepEqual([7,11,13,19,21].map(m=>parents.get(m).sort()),
    [[3,3,5],[3,5,9],[3,5,9],[3,9,9],[5,5,9]]);
 }
 return {h,edges,W};
}

// Take the seven incident sums for each axis as digits in base 32.
// Each coordinate has absolute value at most 12. Distinct vectors have
// distinct keys and all intermediate packed integers are below 2^40.
function parity(W){
 const weight=all.map(x=>[0,0]);
 for(let k=0;k<14;k++)for(let [x,y,v] of W[k]){
   let p=v*32**(k>>1);
   weight[x][k%2]+=p;weight[y][k%2]+=p;
 }
 const order=T.slice().sort((a,b)=>orbit(a)-orbit(b));
 const left=order.filter((_,i)=>i%2),right=order.filter((_,i)=>!(i%2));
 const M=new Map(),out=[];
 function walk(A,accept,j=0,r=0,s=0,m=0){
  if(j===A.length){accept(r+','+s,m);return}
  let [v,w]=weight[A[j]];
  walk(A,accept,j+1,r+v,s+w,m|1<<j);
  walk(A,accept,j+1,r-v,s-w,m);
 }
 walk(left,(key,m)=>{
    if(!M.has(key))M.set(key,[]);
    M.get(key).push(m);
 });
 walk(right,(key,m)=>{
   if(!M.has(key))return;
   for(let n of M.get(key)){
    let p=new Int8Array(128);
    left.forEach((x,j)=>p[x]=(n>>j)&1);
    right.forEach((x,j)=>p[x]=1-((m>>j)&1));
    out.push(p);
   }
 });
 return out;
}

// Solve the sign equations by triangular substitution and direct tests.
// No spatial symmetry quotient or complement has yet been taken.
function lift(p,W,accept){
 let groups=W.flatMap(list=>[0,1].map(c=>list.filter(([x,y])=>(p[x]^p[y])===c)
    .flatMap(([x,y,v])=>[x,y,p[x]&&p[y]?-v:v]))).filter(A=>A.length);
 const lead=new Map();
 function row(a,b){
   while(a.size){
    let j=Math.max(...a);
    if(!lead.has(j)){a.delete(j);lead.set(j,[[...a],b]);return true}
    let [r,t]=lead.get(j);
    a.delete(j);b^=t;
    for(let v of r)if(a.has(v))a.delete(v);else a.add(v);
   }
   return !b;
 }
 // Reflection and translation of all slopes by an even integer allow
 // one chosen lift of each occupied parity to be fixed.
 for(let t of [0,1]){
  let x=T.find(y=>p[y]===t);
  if(x!==undefined)row(new Set([x]),0);
 }
 for(let group of groups){
  let a=new Set(),s=0;
  for(let k=0;k<group.length;k+=3){
   a.add(group[k]);a.add(group[k+1]);s+=group[k+2];
  }
  assert.equal(3*a.size,2*group.length);
  if(s%2||!row(a,(s>>1)&1))return;
 }
 const assign=T.map(x=>lead.get(x)),f=new Int8Array(128);
 const free=T.filter(x=>!lead.has(x));
 for(let mask=0;mask<2**free.length;mask++){
  let k=0;
  for(let j=0;j<35;j++){
    let a=assign[j],x=T[j];
    if(!a)f[x]=mask>>(k++)&1;
    else{
      let z=a[1];
      for(let y of a[0])z^=f[y];
      f[x]=z;
    }
  }
  let ok=true;
  for(let a of groups){
    let t=0;
    for(let j=0;j<a.length;j+=3)t+=f[a[j]]===f[a[j+1]]?a[j+2]:-a[j+2];
    if(t){ok=false;break}
  }
  if(ok)accept(T.map(x=>p[x]+2*f[x]));
 }
}

// Apply a single symmetry quotient to the completed top assignments.
// Additive translation is removed by normalizing the first triple to 0.
const position=new Map(T.map((x,i)=>[x,i]));
const maps=[1,-1].flatMap(d=>S.map((_,j)=>T.map(x=>position.get(swap(x,d,j)))));
function canonical(z){
 let best='4';
 for(let map of maps)for(let sign of [1,-1]){
   let ref=z[map[0]],out='';
   for(let j of map)out+=(sign*(z[j]-ref))&3;
   if(out<best)best=out;
 }
 return best;
}

function top(id){
 const {edges,W}=graph(id),p=parity(W),z=new Set();
 let count=0;
 for(let u of p)lift(u,W,l=>{count++;z.add(canonical(l))});
 return {p:p.length,count,z,edges};
}

// Lower two layers. Make ONE dictionary for all 4^8 assignments of
// the empty set and singletons. Keys represent all 14 derivative sums.
// Two 14-bit packed vectors use even positions for their low bit.
const lowBits=0x5555555;
const plus=(a,b)=>(a^b)^(((a&b)&lowBits)<<1);
function lower(edges,z){
 const coeff=all.map(x=>Array(14).fill(0));
 for(let {x,y,a,b} of edges){
  let j=S.indexOf(b)+(a===100?7:0),s=Math.sign(a);
  coeff[x][j]-=s;coeff[y][j]+=s;
 }
 function pack(t){return t.reduce((n,x,j)=>n|((x&3)<<(2*j)),0)}
 const data=coeff.map(a=>[0,1,2,3].map(b=>pack(a.map(x=>x*b))));
 const M=new Map();
 const small=[0,...S],l=new Int8Array(128);
 for(let m=0;m<65536;m++){
  let k=0;
  for(let j=0;j<8;j++)k=plus(k,data[small[j]][m>>(2*j)&3]);
  if(!M.has(k))M.set(k,[]);
  M.get(k).push(m);
 }
 const bySite=S.map(b=>edges.filter(e=>e.b===b));
 function exact(){
  for(let list of bySite){
   let im=0,r=0;
   for(let {x,y,a} of list){
      let d=(l[y]-l[x])&3;
      if(a===100){
       if(d===2)return false;
       im+=d===3?-1:d;
      }else if(d===2)r+=a;
   }
   if(im||r)return false;
  }
  return true;
 }
 let out=P.map(x=>edges.filter(e=>e.x===x));
 let hits=0,leaves=0,domains=0;
 for(let word of z){
  let k=0;
  for(let j=0;j<T.length;j++){
   let x=T[j];l[x]=Number(word[j]);k=plus(k,data[x][(-l[x])&3]);
  }
  let choices=out.map((list,j)=>{
    let x=P[j],opts=[];
    trial:for(let v=0;v<4;v++){
     let need=0,forbid=0,used=0;
     for(let {y,a,b} of list){
      let two=((l[y]-v)&3)===2;
      if(a===100&&two)continue trial;
      if(a===1&&two)used|=b;
      if(a===-1){if(two)need|=b;else forbid|=b}
     }
     opts.push({x,v,need,forbid,used,add:data[x][(-v)&3]});
    }
    return opts;
  });
  if(choices.some(list=>!list.length))continue;
  domains++;
  // Partition by the exact subset of sites with a negative difference
  // congruent to 2. Then no two positive differences there may coincide.
  for(let D=0;D<128;D++){
   let sets=[],bad=false;
   for(let opts of choices){
    let a=opts.filter(t=>!(t.need&~D)&&!(t.forbid&D)&&!(t.used&~D));
    if(!a.length){bad=true;break}
    sets.push(a);
   }
   if(bad)continue;
   sets.sort((a,b)=>a.length-b.length);
   function run(i,key,mask){
    if(i<21){
     for(let t of sets[i])if(!(mask&t.used)){
      l[t.x]=t.v;
      run(i+1,plus(key,t.add),mask|t.used);
     }
     return;
    }
    leaves++;
    let A=M.get(key);
    if(!A)return;
    for(let m of A){
     hits++;
     for(let j=0;j<8;j++)l[small[j]]=m>>(2*j)&3;
     assert(!exact(),'admissible assignment '+JSON.stringify([...l]));
    }
   }
   run(0,k,0);
  }
 }
 return {domains,leaves,hits};
}
const compare=process.argv.includes('--compare')?require('./159-verify.cjs'):null;
for(let j=0;j<3;j++){
 const {p,count,z,edges}=top(j);
 if(compare)assert.deepEqual(z,new Set(compare[j].map(canonical)));
 let {domains,leaves,hits}=lower(edges,z);
 console.log(masks[j],{p,count,orbits:z.size,domains,leaves,hits});
 assert.deepEqual([p,z.size,domains,leaves],[
  [2048,768,344,3959218],[3572,9296,3934,108110],[0,0,0,0]
 ][j]);
}
console.log('PASS: separate enumeration and exact derivative lookup.');
