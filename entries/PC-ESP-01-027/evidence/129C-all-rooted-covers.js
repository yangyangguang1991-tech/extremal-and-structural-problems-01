// Independent check for 129C. Requires only Node.js.
// No orbit identification. Form the polynomial first in Y=exp(2J)
// and shift all six coordinates from Y to X+1 at the very end.
"use strict";

const identity = [0,1,2];
const permutations = [
  [0,1,2],[1,0,2],[2,1,0],[0,2,1],[1,2,0],[2,0,1]
];
const graphs = [
  // K4. The first three edges use identity matchings.
  [[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],
  // Two pairs of parallel edges. A different spanning tree from
  // the one used in the other verifier is allowed.
  [[0,1],[1,3],[2,3],[0,1],[0,2],[2,3]]
];

function lift(ends, m, chord) {
  return ends.map(([a,b],j)=>{
    let p=(j<3 ? identity : chord[j-3]);
    let batch=[];
    for(let i=0;i<m;i++) batch.push([4*i+a,4*p[i]+b]);
    return batch;
  });
}
function connected(edges,n) {
  let seen=1;
  for(let k=0;k<n;k++){
    for(const batch of edges) for(const [i,j] of batch){
      let e=(1<<i)|(1<<j);
      if(seen&e) seen|=e;
    }
  }
  return seen===(1<<n)-1;
}

// Each configuration has a single monomial in Y.
// Pin the designated first spin +1 by symmetry. Even observations
// have the same means as before pinning.
function moments(cover,m,radix) {
  const out=new Map();
  for(let word=0;word<(1<<(4*m));word+=2){
    let index=0;
    for(let j=5;j>=0;j--){
      index*=radix;
      for(const [u,v] of cover[j]) if(((word>>u)&1)===((word>>v)&1)) index++;
    }
    let b=0,c=0,d=0;
    for(let i=0;i<m;i++){
      b+=word&(2<<(4*i)) ? -1 : 1;
      c+=word&(4<<(4*i)) ? -1 : 1;
      d+=word&(8<<(4*i)) ? -1 : 1;
    }
    if(!out.has(index)) out.set(index,[0,0,0,0,0,0,0,0]);
    let a=out.get(index);
    a[0]++; a[1]+=b; a[2]+=c; a[3]+=d;
    a[4]+=c*d; a[5]+=b*d; a[6]+=b*c; a[7]+=b*c*d;
  }
  // Sparse coefficients of Z^2 and N in the same pass.
  let raw=Array.from(out), both=new Map();
  for(const [i,a] of raw) for(const [j,b] of raw){
    let t=i+j;
    if(!both.has(t)) both.set(t,[0,0]);
    let z=both.get(t);
    z[0]+=a[0]*b[0];
    z[1]+=a[1]*b[4]+a[2]*b[5]+a[3]*b[6]-a[0]*b[7];
  }
  return Array.from(both);
}

function shift(data,r) {
  // Taylor shift using only adjacent integer additions.
  let high=0;
  for(let stride=1;stride<data.length;stride*=r){
    for(let start=0;start<data.length;start+=stride*r){
      for(let pass=0;pass<r-1;pass++){
        for(let j=r-2;j>=pass;j--){
          let a=start+j*stride;
          for(let i=a;i<a+stride;i++){
            const s=data[i]+data[i+stride];
            if(!Number.isSafeInteger(s)) throw Error("integer range");
            if(s>high) high=s;
            if(-s>high) high=-s;
            data[i]=s;
          }
        }
      }
    }
  }
  return high;
}

function check(base,cover,m) {
  const radix=2*m+3, P=new Float64Array(radix**6);
  for(let [i,a] of base) for(let [j,b] of cover) P[i+j]+=a[0]*b[1]-a[1]*b[0];
  // Before the shift the sum of absolute values over all expanded
  // terms is <= 8*m^3 * 2^6 * 2^(2*(4*m-1)) < 2^53.
  let high=shift(P,radix);
  let count=0,peak=0;
  for(let c of P) {
    if(c<0) throw Error("negative coefficient");
    if(c!==0) count++;
    if(c>peak) peak=c;
  }
  if(count===0) throw Error("identically zero");
  return [count,peak,high];
}

function run(m,g) {
  const ps=permutations.slice(0,m===2?2:6);
  let varied=0,npositive=0,max=0,top=0,examined=0;
  const base=moments(lift(graphs[g],1,[identity,identity,identity]),1,2*m+3);
  for(const p of ps) for(const q of ps) for(const r of ps){
    let liftEdges=lift(graphs[g],m,[p,q,r]);
    examined++;
    if(!connected(liftEdges,4*m)) continue;
    let result=check(base,moments(liftEdges,m,2*m+3),m);
    varied++;
    npositive+=result[0];
    max=Math.max(max,result[1]);
    top=Math.max(top,result[2]);
  }
  if(varied!==(m===2?7:194)) throw Error("connected count");
  return [m,g,examined,varied,npositive,max,top];
}
for(let d of [2,3]) for(let graph of [0,1]) console.log(run(d,graph).join(" "));
