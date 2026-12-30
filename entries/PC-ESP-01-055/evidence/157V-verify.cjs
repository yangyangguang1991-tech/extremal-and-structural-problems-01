"use strict";
// 157V. Exact integer examples of the truncated bilinear forms and inertia.
const check=(b,m)=>{if(!b)throw Error(m);};
const array=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const matrix=(n,f)=>array(n,i=>array(n,j=>f(i,j)));
const apply=(M,v)=>M.map(row=>row.reduce((s,x,i)=>s+x*v[i],0n));
function inertia(M){
  // Congruence elimination. A zero diagonal block with nonzero off-diagonal
  // entry supplies a new nonzero pivot by adding a coordinate.
  let pos=0;
  while(M.length){
    let p=M.findIndex((r,i)=>r[i]!==0n);
    if(p<0){
      p=M.findIndex(r=>r.some(x=>x!==0n));if(p<0)break;
      const q=M[p].findIndex(x=>x!==0n);
      for(let j=0;j<M.length;j++)M[p][j]+=M[q][j];
      for(let i=0;i<M.length;i++)M[i][p]+=M[i][q];
    }
    const v=M[p][p];check(v!==0n,"pivot");if(v>0n)pos++;
    const idx=array(M.length,i=>i).filter(i=>i!==p);
    M=matrix(idx.length,(a,b)=>{
      const i=idx[a],j=idx[b];return (M[i][j]*v-M[i][p]*M[p][j])*(v>0n?1n:-1n);
    });
  }
  return pos;
}
function witness(K,cut,jump,e){
  const n=K[0].length;
  const a=array(n,i=>i<cut?BigInt(1+(i*i+7*e)%13):0n);
  const b=array(n,i=>i>=cut?BigInt(1+(3*i+5*e)%17):0n);
  const A=apply(K,a),B=apply(K,b),h=jump-1,l=jump;
  const s=2n*B[h]*B[l],t=A[h]*B[l]+A[l]*B[h];
  return array(n,i=>a[i]*s-b[i]*t);
}
const trans=M=>M[0].map((_,i)=>M.map(row=>row[i]));
const sum=a=>a.reduce((x,y)=>x+y,0n);
let tests=0,prefixes=0,strict=0,rectangular=0;
for(let m=2;m<=6;m++)for(let n=2;n<=7;n++)for(let p=1;p<=3;p++)
for(let i=1;i<m;i++)for(let j=1;j<n;j++){
  const e=m+n+p+i+j;
  const K=array(m,r=>array(n,s=>BigInt(e+1+(r+1)*(s+1))**BigInt(p)));
  const u=witness(trans(K),i,j,e),v=witness(K,j,i,e+2);
  const C=array(m,r=>array(n,s=>u[r]*K[r][s]*v[s]));
  const rows=C.map(sum),cols=trans(C).map(sum);
  check([...rows,...cols].every(x=>x>0n),"positive weights");
  const Q=array(m,()=>array(n,()=>0n));
  for(let a=0;a<m;a++)for(let b=0;b<n;b++){
    Q[a][b]=C[a][b]+(a?Q[a-1][b]:0n)+(b?Q[a][b-1]:0n)-(a&&b?Q[a-1][b-1]:0n);
    check(Q[a][b]>=0n,"prefix");prefixes++;
  }
  const L=cols.reduce((x,y)=>x*y,1n);
  function count(X,threshold){
    return inertia(matrix(m,(r,s)=>sum(cols.map((c,b)=>X[r][b]*X[s][b]*(L/c)))-
                     (r===s?threshold*threshold*rows[r]*L:0n)));
  }
  check(count(C,1n)===1,"only first above one");
  const Y=C.map((row,r)=>row.map((x,s)=>x*BigInt(1+(m-r)*(n-s))));
  check(count(Y,1n)>=2,"second strictly above one");
  const more=count(Y,2n);if(more>=2)strict++;
  check(more>=2,"second actually above two in samples");
  tests++;if(m!==n)rectangular++;
}
console.log("157V PASS",{tests,rectangular,prefixes,strict});
