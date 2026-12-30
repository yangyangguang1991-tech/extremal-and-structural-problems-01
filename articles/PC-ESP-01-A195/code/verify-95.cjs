'use strict';
// Verify cyclic starters by counting all unordered pairs, with -1 denoting infinity.
function check(n,partition){
  const P=Array.from({length:n},(_,k)=>partition.map(B=>B.map(v=>v===-1?-1:(v+k)%n)));
  const points=partition.flat().sort((x,y)=>x-y);
  if(points.some((u,i)=>u!==i+n-points.length))throw Error("Base partition");
  const E=P.map(B=>new Set(B.flatMap(T=>T.flatMap((u,i)=>T.slice(i+1).map(v=>[u,v].sort((a,b)=>a-b).join(','))))));
  for(let i=0;i<points.length;i++)for(let j=i+1;j<points.length;j++){
    if(E.filter(S=>S.has([points[i],points[j]].join(','))).length!==2)throw Error("Row pair");
  }
  let hist={};
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
    let k=[...E[i]].filter(e=>E[j].has(e)).length;
    if(!k)throw Error("Column pair");
    hist[k]=(hist[k]||0)+1;
  }
  console.log({n,hist,baseIntersections:E.slice(1,1+(n>>1)).map(S=>[...S].filter(e=>E[0].has(e)).length)});
}
check(10,[[0,1,3,5],[2,9],[4,8],[6,7]]);
check(17,[[-1,0,1],[2,12,16],[3,5,11],[4,7,15],[6,13,8],[9,10,14]]);
