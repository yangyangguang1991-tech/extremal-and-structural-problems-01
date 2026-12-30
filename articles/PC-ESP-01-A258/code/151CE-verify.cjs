'use strict';
// node 151CE-verify.cjs
// Enumeration uses graph reachability. No floating point geometry.
const assert = require('node:assert/strict');
const bit=i=>1<<i;
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};
const seq=n=>Array.from({length:n},(_,i)=>i);

function build(r,groups){
  const m=groups.reduce((a,g)=>a+g.codes.length,0), d=r+m;
  const R=bit(r)-1, N=bit(d)-1;
  const options=seq(d).map(j=>j<r ? [bit((j+1)%r)|bit((j+r-1)%r),0] : [3,R^3]);
  for(let j=0;j<r;j++) options[j][1]=R^bit(j)^options[j][0];
  let a=r;
  for(const {block,codes} of groups){
    for(const c of codes){
      block.forEach((j,k)=>options[j][1-((c>>k)&1)]|=bit(a));
      a++;
    }
  }
  function closure(w){
    const reach=options.map((pair,i)=>pair[(w>>i)&1]|bit(i));
    for(let k=0;k<d;k++)for(let i=0;i<d;i++)if(reach[i]&bit(k))reach[i]|=reach[k];
    let common=N;
    for(const mask of reach)common&=mask;
    assert(common>0); // unique terminal component
    return common;
  }
  return {r,d,R,N,options,closure};
}

function faces(graph,expected){
 const {r,d,R,N,closure}=graph;
 assert(d<=12);
 const S=3**d, powers=seq(d).map(i=>3**i);
 const plus=new Int32Array(S),minus=new Int32Array(S),stable=new Int32Array(S);
 const seen=new Set(),fv=seq(d+1).map(()=>0),mx=seq(d+1).map(()=>0);
 const hist={}; let allMiss=0,tri=0;
 for(let t=0;t<S;t++){
   let j=-1,w=0;
   for(let i=0,y=t;i<d;i++,y=Math.floor(y/3)){
      if(y%3===2){j=i;break;}
      if(y%3===1)w|=bit(i);
   }
   if(j===-1){
     const C=closure(w);
     plus[t]=C&w;minus[t]=C&~w;stable[t]=C;
     hist[d-pop(C)]=(hist[d-pop(C)]||0)+1;
     allMiss|=N^C;
   }else{
     // Union and intersection over the two half-cubes.
     const a=t-powers[j], b=t-2*powers[j];
     plus[t]=plus[a]|plus[b];minus[t]=minus[a]|minus[b];
     stable[t]=stable[a]&stable[b];
   }
   const key=plus[t]*bit(d)+minus[t];
   if(seen.has(key))continue;
   seen.add(key);
   const U=plus[t]&minus[t], k=pop(U), z=pop(stable[t]&U);
   fv[k]++;mx[k]=Math.max(mx[k],k-z);
   if(3<=k&&k<d)assert(z>=2);
   if(k===2){
     let small=new Set();
     const e=U&-U, f=U^e;
     for(const p of [0,e,f,U]){
       const w=(plus[t]&~U)|p,C=closure(w);
       small.add((C&w)*bit(d)+(C&~w));
     }
     assert(small.size===3||small.size===4);
     if(small.size===3)tri++;
   }
 }
 assert.equal(allMiss,N);assert(tri>0);assert.equal(fv[0],expected);
 assert.equal(fv[d],1);assert.equal(fv[d-1],2*d);
 assert.equal(fv.reduce((s,x,k)=>s+(k%2?-x:x),0),1);
 console.log({d,policyCubes:S,policiesByMissingCount:hist,tri,fv,maxUnstableFree:mx});
}
faces(build(5,[{block:seq(5),codes:[0,31]}]),119);
faces(build(9,[{block:[0,3,6],codes:[7]},{block:[1,4,7],codes:[7]}]),15*15*8-9);

// Full 24-state instance. First take transitive closure using only P as
// intermediate nodes. Every T option returns to the common P component.
// If an arc from a reached T enters the last P node, all P are then reached.
function full(){
 const graph=build(12,seq(3).map(j=>({block:[j,j+3,j+6,j+9],codes:[7,11,13,14]})));
 const {r,d,R,N,options,closure}=graph;
 let vertices=0,words=0;
 let hist=seq(d+1).map(()=>0);
 for(let p=0;p<=R;p++){
    const a=options.slice(0,r).map((pair,i)=>pair[(p>>i)&1]|bit(i));
    for(let k=0;k<r;k++)for(let i=0;i<r;i++)if(a[i]&bit(k))a[i]|=a[k];
    let base=N,all=0;
    for(const mask of a){base&=mask;all|=mask;}
    const lost=R&~base,t=base&~R;
    assert(pop(lost)<=1);
    for(let j=r;j<d;j++)for(const mask of options[j])assert(mask&base&R);
    for(let w=p;w<=N;w+=bit(r)){
       let C=base;
       if(lost&&((lost&3)?(t&~w):(t&w))) C=all;
       if((w%8191)===0)assert.equal(C,closure(w));
       if((w&~C)===0)vertices++; // representative with all absent choices zero
       hist[d-pop(C)]++;words++;
    }
 }
 assert.equal(words,bit(d));assert.equal(vertices,224**3-12);assert(hist[3]>0);
 console.log({d,words,vertices,policiesByMissingCount:hist.slice(0,4)});
}
full();
