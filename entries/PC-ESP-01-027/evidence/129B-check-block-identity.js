// Exact checks of (1) in 129B, with nontrivial exterior components.
// K_e=exp(2 J_e) and R_v=exp(2 h_v) are integers in the tests.
// Negative R_v are allowed by the polynomial identity.
// Bit s at vertex v records the spin on lift s, with 1 for +.
"use strict";
function bit(word,i) { return (word>>i)&1; }
function size(t) {
  let k=0;
  while(t) { t&=t-1; k++; }
  return k;
}
function inside(t,[u,v]) {return bit(t,u)&&bit(t,v);}
function cut(t,[u,v]) {return bit(t,u)!==bit(t,v);}

// Return 2^|S| times prod_{e in B[S]} K_e times the weight of
// connected even currents on S, with the corresponding signs.
function connectedWeights(B,b,twisted) {
  const A=[1n], C=[0n];
  for(let s=1;s<(1<<b);s++) {
    let z=0n;
    for(let q=s;;q=(q-1)&s) {
      let w=1n;
      for(let e of B) if(inside(s,e)) {
        let [u,v,k,c]=e;
        if((bit(q,u)^bit(q,v))===(twisted?c:0)) w*=k*k;
      }
      z+=w;
      if(!q) break;
    }
    A[s]=z;
    // Separate the connected component of the smallest vertex.
    let root=s&-s;
    for(let t=(s-1)&s;t;t=(t-1)&s) if(t&root) {
      let weight=C[t]*A[s^t];
      for(let e of B) if(inside(s,e)&&cut(t,e)) weight*=e[2];
      z-=weight;
    }
    C[s]=z;
  }
  return C;
}

function enumerate(E,R,s) {
  let z=0n;
  for(let word=0;word<(1<<(2*R.length));word++) {
    let ok=true;
    for(let i=0;i<R.length;i++) if(bit(s,i)&&bit(word,2*i)===bit(word,2*i+1)){
      ok=false; break;
    }
    if(!ok) continue;
    let w=1n;
    for(let i=0;i<R.length;i++){
      if(bit(word,2*i)) w*=R[i];
      if(bit(word,2*i+1)) w*=R[i];
    }
    for(let [a,b,k,c] of E){
      if(bit(word,2*a)===bit(word,2*b+c)) w*=k;
      if(bit(word,2*a+1)===bit(word,2*b+1-c)) w*=k;
    }
    z+=w;
  }
  return z;
}

function test(name,b,B,T,R) {
  let before=B.map(([u,v,k])=>[u,v,k,0]);
  let lhs=(1n<<BigInt(b))*(enumerate(before.concat(T),R,0)-enumerate(B.concat(T),R,0));
  let oldC=connectedWeights(B,b,false), newC=connectedWeights(B,b,true);
  let rhs=0n, count=0;
  for(let s=1;s<(1<<b);s++) {
    let d=oldC[s]-newC[s];
    if(d<0n) throw Error("unexpected sign");
    if(!d) continue;
    count++;
    let edges=[...T];
    for(let e of before){
      if(cut(s,e)) d*=e[2];
      else if(!inside(s,e)) edges.push(e);
    }
    rhs+=(1n<<BigInt(b-size(s)))*d*enumerate(edges,R,s);
  }
  if(lhs!==rhs||count===0||lhs===0n) throw Error(name+": "+lhs+" != "+rhs);
  console.log(name,count,lhs.toString());
}

// Edge tuples are (v,w,K,twist).
const triangle=[[0,1,2n,1],[1,2,3n,0],[0,2,5n,0]];
const pair=[[0,1,2n,1],[0,1,3n,0]];
const K5=[];
for(let i=0;i<5;i++)for(let j=0;j<i;j++)K5.push([i,j,BigInt(2+(i+j)%5),1]);
test("disjoint_negative_triangles",3,triangle,
  [[0,3,2n,0],[3,4,2n,1],[4,5,3n,0],[3,5,2n,0]],
  [2n,-3n,4n,5n,-6n,7n]);
test("two_exterior_branches",2,pair,
  [[0,2,5n,1],[0,2,3n,0],[1,3,3n,0],[1,3,2n,1],[3,4,3n,1]],
  [2n,3n,5n,7n,11n]);
test("all_crossed_K5",5,K5,
  [[1,5,2n,1],[1,5,4n,0],[2,6,3n,1],[2,6,5n,0]],
  [-2n,3n,-5n,7n,11n,13n,17n]);
