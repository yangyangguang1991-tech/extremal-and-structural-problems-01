// Independent exact check of (1) in 129A on a three-sheeted cactus.
// exp(2J) = 2 on all edges. Two triangles share vertex 0.
// Their permutations around the cycles are (01) and (12).
"use strict";
const id=[0,1,2];
const edges=[[0,1,id],[1,2,id],[2,0,[1,0,2]],[0,3,id],[3,4,id],[4,0,[0,2,1]]];
function *multisets(d,lo=0) {
  if(!d) {yield ""; return;}
  for(let i=lo;i<5;i++) for(let tail of multisets(d-1,i)) yield i+tail;
}
const sets=Array.from({length:6},(_,d)=>[...multisets(d)]);
function moments(m) {
  const n=5*m, weights=[];
  // Index n represents the constant 1, used for unrooted moments.
  for(let word=0;word<(1<<n);word+=2) {
    let spins=Array.from({length:n},(_,i)=>1-2*((word>>i)&1));
    let S=[0,0,0,0,0],same=0;
    for(let i=0;i<n;i++) S[i%5]+=spins[i];
    for(let [a,b,p] of edges) for(let j=0;j<m;j++)
      same+=Number(spins[a+5*j]===spins[b+5*(m===1?0:p[j])]);
    spins.push(1);
    weights.push([spins,S,2**same]);
  }
  // Max absolute raw sum is bounded by 2^14 * 2^18 * 3^5.
  let table=new Map();
  for(let d of [0,1,2,3,4,5]) for(let s of sets[d]) {
    let row=new Float64Array(n+1);
    for(let [spins,S,w] of weights) {
      let v=w;
      for(let i=0;i<s.length;i++) v*=S[+s[i]];
      if(d%2) for(let i=0;i<n;i++) row[i]+=v*spins[i];
      else row[n]+=v;
    }
    table.set(s,Array.from(row,BigInt));
  }
  let Z=table.get("")[n], cache=new Map();
  // Recover the cumulant containing the leading argument by extracting
  // the block of the leading position. Store kappa times Z^(degree/2).
  function scaled(x,s) {
    let key=x+"/"+s;
    if(cache.has(key))return cache.get(key);
    let v=table.get(s)[x]*Z**BigInt((s.length-1)/2);
    for(let mask=1;mask<(1<<s.length)-1;mask++){
      let A="",B="";
      for(let i=0;i<s.length;i++)
        if((mask>>i)&1) A+=s[i]; else B+=s[i];
      if(A.length%2)
        v-=scaled(x,A)*table.get(B)[n]*Z**BigInt(B.length/2-1);
    }
    cache.set(key,v);
    return v;
  }
  return {Z,scaled};
}
const G=moments(1), H=moments(3);
for(let k of [1,2,3]){
  let count=0,repeated=0;
  for(let x=0;x<15;x++) for(let s of sets[2*k-1]){
    let a=x%5;
    let diff=H.scaled(x,s)*G.Z**BigInt(k)-G.scaled(a,s)*H.Z**BigInt(k);
    if((k%2?diff:-diff)<=0n)throw Error("failed at "+x+"/"+s);
    count++;
    if(new Set(a+s).size<2*k)repeated++;
  }
  console.log(2*k,count,repeated);
}
