"use strict";
// Exact support and commutation test over F3 and F4. No external modules.
const three=[[0,0,1,2,0,2,1,0,0],[0,0,0,0,0,1,2,1,2],[1,0,0,1,2,2,2,1,0],[2,0,1,0,0,2,2,1,1],[0,0,2,0,0,2,2,0,1],[2,1,2,2,2,0,1,2,2],[1,2,2,2,2,1,0,2,1],[0,1,1,1,0,2,2,0,0],[0,2,0,1,1,2,1,0,0]];
const four=[[0,3,0,2,2,0,2,1,3],[3,0,0,2,1,0,0,0,1],[0,0,0,1,3,3,3,1,1],[2,2,1,0,1,0,0,1,3],[2,1,3,1,0,2,3,2,2],[0,0,3,0,2,0,0,2,3],[2,0,3,0,3,0,0,2,1],[1,0,1,1,2,2,2,0,0],[3,1,1,3,2,3,1,0,0]];
const eleven=[[0,0,0,1,2,2,2,2,1,0,0],[0,0,0,0,1,2,2,2,2,1,0],[0,0,0,0,0,1,2,2,2,2,1],[1,0,0,0,0,0,1,2,2,2,2],[2,1,0,0,0,0,0,1,2,2,2],[2,2,1,0,0,0,0,0,1,2,2],[2,2,2,1,0,0,0,0,0,1,2],[2,2,2,2,1,0,0,0,0,0,1],[1,2,2,2,2,1,0,0,0,0,0],[0,1,2,2,2,2,1,0,0,0,0],[0,0,1,2,2,2,2,1,0,0,0]];
function assert(b){if(!b)throw Error("failed check")}
function test(G,q){
  const n=G.length, s=(n-1)/2;
  const plus=(x,y)=>q===3?(x+y)%3:x^y;
  const neg=x=>q===3?(3-x)%3:x;
  const mul=(x,y)=>q===3?x*y%3:(x&&y?(x+y-2)%3+1:0);
  const sub=(x,y)=>plus(x,neg(y));
  const idx=Array.from({length:n},(_,i)=>i);
  for(const i of idx){
    assert(G[i].length===n&&G[i][i]===0);
    for(const j of idx)assert(G[i][j]===G[j][i]&&Number.isInteger(G[i][j])&&G[i][j]>=0&&G[i][j]<q);
  }
  function kernel(M,d){
    const piv=[],free=[];
    for(let c=0;c<d;c++){
      const r=piv.length;
      let h=r;while(h<M.length&&M[h][c]===0) h++;
      if(h===M.length){free.push(c);continue}
      [M[h],M[r]]=[M[r],M[h]];
      let a=1;while(a<q&&mul(M[r][c],a)!==1)a++;
      assert(a<q);
      M[r]=M[r].map(x=>mul(a,x));
      for(let i=0;i<M.length;i++)if(i!==r){
        const b=M[i][c];
        M[i]=M[i].map((x,j)=>sub(x,mul(b,M[r][j])));
      }
      piv.push(c);
    }
    return free.map(c=>{
      const x=Array(d).fill(0);x[c]=1;
      piv.forEach((j,k)=>x[j]=neg(M[k][c]));
      return x;
    });
  }
  const counts=[0,0,0],hist={},bad=[];
  for(let h=1;h<(1<<n);h++){
    const S=idx.filter(i=>h>>i&1), d=S.length;
    if(d<s||d>s+2)continue;
    counts[d-s]++;
    const C=idx.filter(i=>!(h>>i&1));
    const a=kernel(C.map(i=>S.map(j=>G[i][j])),d);
    assert(a.length===[0,1,3][d-s]);
    const b=a.map(v=>idx.map(i=>S.reduce((t,j,r)=>plus(t,mul(G[i][j],v[r])),0)));
    assert(b.every(v=>C.every(i=>v[i]===0)));
    if(d===s+1)assert(S.every((i,r)=>a[0][r]||b[0][i]));
    if(d!==s+2)continue;
    const W=[[0,1],[0,2],[1,2]].map(([u,v])=>
       S.map((i,r)=>sub(mul(a[u][r],b[v][i]),mul(a[v][r],b[u][i]))));
    const zeroSum=t=>W.every(w=>w.reduce((z,x,k)=>t>>k&1?plus(z,x):z,0)===0);
    assert(zeroSum((1<<d)-1));
    S.forEach((_,r)=>assert(!zeroSum(1<<r)));
    const fails=[];
    for(let t=1;t<1<<(d-1);t++)if(zeroSum(t))fails.push(S.filter((_,r)=>t>>r&1));
    hist[fails.length]=(hist[fails.length]||0)+1;
    if(fails.length)bad.push([S,fails]);
  }
  return {n,q,counts,hist,bad};
}
for(const [G,q,expected] of [[three,3,[72,12,0]],[four,4,[84,0,0]],[eleven,4,[154,143,33]]]){
  const {n,counts,hist,bad}=test(G,q);
  assert([0,1,3].every((k,i)=>(hist[k]||0)===expected[i]));
  assert(counts.join()===(n===9?'126,126,84':'462,462,330'));
  console.log(JSON.stringify({n,q,counts,hist,firstFailure:bad[0]||null}));
}

