'use strict';
// Count restricted affine functions by tight-set size, then bisect in breadth-first order.
function cubes(rank) {
  let dist=new Map([[8,1n]]);
  for (const bit of (rank-1).toString(2)) {
    const next=new Map();
    const add=(d,n)=>next.set(d,(next.get(d)||0n)+n);
    for(const [size,v] of dist) {
      if(size===0) add(0,16n*v);
      else {
        const multiple=v*BigInt(8/size);
        add(size,multiple);
        if(bit==="1"){
          add(0,multiple);
          if(size>=2) add(size/2,multiple*BigInt(2*size-2));
        }
      }
    }
    dist=next;
  }
  return [...dist.values()].reduce((s,t)=>s+t,0n);
}
function verify() {
  let leaves=0,maximum=0,plateau=0;
  const queue=[[1,1,0]];
  for(let j=0;j<queue.length;j++) {
    const [s,a,d]=queue[j];
    if(d>31) throw Error('Cell did not close.');
    const S=BigInt(s),A=BigInt(a),B=A+1n;
    const top=2n*S*S>A*B ? S : B;
    const bot=2n*S*S>A*B ? A : 2n*S;
    let U=(2n*top-bot)**2n,V=bot**2n;
    if(2n*U<V){U=1n;V=2n;}
    if(100000000n*B**4n*(V**2n-U*V+U**2n)>172435161n*V**2n*cubes(a)){
      queue.push([2*s,2*a,d+1],[2*s,2*a+1,d+1]);
    } else {
      leaves++;
      if(2n*U===V) plateau++;
      maximum=Math.max(maximum,d);
    }
  }
  if(leaves!==39283||plateau!==39277||maximum!==29)throw Error('Incorrect counts');
  for(const [a,b] of [[43,64],[689,1024]]) {
    const x=BigInt(a),q=BigInt(b),d=q-x;
    const t=2n*q*x**4n+3n*x**5n+d**3n*x*x+2n*d**5n;
    if(1000n*t<=1899n*5n*q*cubes(a)||4n*t<=15n*q*x**4n)throw Error('Scope comparison');
  }
  const z=179844069n, n=cubes(Number(z)),v=300000000n*z**4n;
  if(n!==455008928643454880630089019579769n||v<=4n*172435160n*n||v>4n*172435161n*n)throw Error('Limit check');
  return {leaves,plateau,maximum,rank:z.toString(),count:n.toString()};
}
console.log(JSON.stringify(verify()));
