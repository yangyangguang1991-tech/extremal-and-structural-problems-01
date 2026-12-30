"use strict";
// 157S. Exact integer examples of the truncated bilinear forms and inertia.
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
let cases=0,prefixes=0,nontrivial=0;
for(let n=2;n<=9;n++)for(let power=1;power<=5;power++)for(let cut=1;cut<n;cut++)for(let e=0;e<8;e++){
  const K=matrix(n,(i,j)=>BigInt(e+1+(i+1)*(j+1))**BigInt(power));
  const a=array(n,i=>i<cut?BigInt(1+(i*i+7*e)%13):0n);
  const b=array(n,i=>i>=cut?BigInt(1+(3*i+5*e)%17):0n);
  const A=apply(K,a),B=apply(K,b),h=cut-1,l=cut;
  const s=2n*B[h]*B[l],t=A[h]*B[l]+A[l]*B[h];
  const u=array(n,i=>a[i]*s-b[i]*t),v=apply(K,u);
  check(u.every((x,i)=>x*v[i]>0n),"positive diagonal");
  // D=diag(v_i/u_i)>0 makes K u = D u. The second eigenvector
  // for D^(-1/2) K D^(-1/2) is proportional to D^(1/2) u.
  const C=matrix(n,(i,j)=>K[i][j]*u[i]*u[j]);
  const Q=matrix(n,()=>0n);
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){
    Q[i][j]=C[i][j]+(i?Q[i-1][j]:0n)+(j?Q[i][j-1]:0n)-(i&&j?Q[i-1][j-1]:0n);
    check(Q[i][j]>0n,"prefix");prefixes++;
    if(i>=cut&&j>i&&Q[i][j]<Q[i][i])nontrivial++;
  }
  const diag=(i,j)=>i===j?u[i]*v[i]:0n;
  check(inertia(matrix(n,(i,j)=>C[i][j]-diag(i,j)))===1,"unpumped inertia");
  const F=matrix(n,(i,j)=>BigInt(2+(n-i)*(n-j)));
  check(inertia(matrix(n,(i,j)=>F[i][j]*C[i][j]-diag(i,j)))>=2,"increased inertia");
  cases++;
}
for(let d=1n;d<=60n;d++){
  let num=1n,den=1n,fact=1n;
  for(let j=0n;j<100n;j++){
    const a=num,b=den*fact;
    num*=2n*j+1n;den*=2n*j+d;fact*=(2n*j+1n)*(2n*j+2n);
    // Spherical moments -> M0 coefficients -> differential equation.
    check((2n*j+2n)*(2n*j+d)*num*b===a*den*fact,"ODE");
  }
}
console.log("157S PASS",{cases,prefixes,nontrivial});
