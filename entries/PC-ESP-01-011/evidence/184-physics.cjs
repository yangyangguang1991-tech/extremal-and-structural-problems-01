// Gaussian-integer cross-check of the physics reduction for embedded complex frames.
// All scalar values of amplitudes, Pauli sums, and inequalities are BigInts.
'use strict';
const assert=require('node:assert/strict');
const zero=[0n,0n],one=[1n,0n];
const add=([a,b],[c,d])=>[a+c,b+d],cj=([a,b])=>[a,-b];
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const norm=([a,b])=>a*a+b*b;
const scale=([a,b],s)=>[s*a,s*b];
const sum=(n,f)=>Array.from({length:n},(_,i)=>f(i)).reduce(add,zero);
const product=xs=>xs.reduce(mul,one);
const vec=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const S=3n**16n;
const stats={sixIdentities:0,pairings:0,diagonalCS:0,sameShell:0,smallest:0};
function frame(v,perm){
  const q=v.length;
  assert.equal(v.reduce((s,z)=>s+norm(z),0n),3n);
  // 3U = 3I - (1-i) v v*, followed by permuting columns.
  const U=vec(q,i=>perm.map(j=>add(i===j?[3n,0n]:zero,mul([-1n,1n],mul(v[i],cj(v[j]))))));
  for(let i=0;i<q;i++)for(let j=0;j<q;j++)
    assert.deepEqual(sum(q,k=>mul(cj(U[k][i]),U[k][j])),i===j?[9n,0n]:zero);
  return U;
}
const A=frame([one,[0n,1n],one,zero],[0,2,3,1]);
const B=frame([[0n,1n],zero,one,[0n,-1n]],[2,3,0,1]);
const C=frame([[1n,1n],one],[0,1]);
const encode=(d,q)=>d.reduceRight((m,i)=>m*q+i,0);
const digit=(m,q,j)=>Math.floor(m/q**j)%q;
function gamma(q){
  const table=Array(q**8).fill(zero);
  for(let x=0;x<q;x++)for(let y=0;y<q;y++)
  for(let u=0;u<q;u++)for(let v=0;v<q;v++){
    const d=[x,x^u,x^v,x^u^v,y,y^u,y^v,y^u^v];
    table[encode(d,q)]=one;
  }
  return table;
}
function prefix(t,q){
  for(let j=0;j<8;j++){
    const h=q**j;
    for(let i=0;i<t.length;i++)if(digit(i,q,j)>0)t[i]=add(t[i],t[i-h]);
  }
  return t;
}
const odd=i=>i.toString(2).split('1').length%2===0;
const planes=[],bases=[];
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let k=j+1;k<8;k++)for(let l=k+1;l<8;l++)
  ((i^j^k^l)===0?planes:bases).push([i,j,k,l]);
assert.equal(planes.length,14);assert.equal(bases.length,56);
function local(U){
  const q=U.length;
  let amps=gamma(q);
  for(let j=0;j<8;j++){
    const h=q**j,old=amps;
    amps=vec(q**8,index=>{
      const r=digit(index,q,j);
      return sum(q,x=>mul(old[index+(x-r)*h],j<4?cj(U[x][r]):U[x][r]));
    });
  }
  const L=prefix(amps.map(z=>[norm(z),0n]),q);
  // Use X^x Z^z representatives, since the omitted phases have fourth power one.
  const wr=vec(q*q,w=>{
    const x=w%q,z=Math.floor(w/q);
    return vec(q,r=>sum(r+1,k=>sum(q,i=>
      scale(mul(cj(U[i^x][k]),U[i][k]),odd(i&z)?-1n:1n))));
  });
  const W=BigInt(q),cache=new Map();
  function sumTracePairs(pairs,signs){
    const parts=pairs.map(([i,j])=>Math.min(i,j)*q+Math.max(i,j)).sort((i,j)=>i-j);
    const key=signs+'|'+parts.join(',');
    if(cache.has(key))return cache.get(key);
    const spectra=pairs.map(([i,j])=>wr.map((row,w)=>{
      const val=mul(row[i],cj(row[j]));
      assert.equal(val[1],0n);
      return signs&&odd((w%q)&Math.floor(w/q))?-val[0]:val[0];
    }));
    let t=0n;
    for(let x=0;x<q*q;x++)for(let y=0;y<q*q;y++)
      t+=spectra[0][x]*spectra[1][y]*spectra[2][x^y];
    cache.set(key,t);return t;
  }
  const bounds=new Map();
  function f(triple){
    const key=triple.map(r=>r+1).sort().join(',');
    if(bounds.has(key))return bounds.get(key);
    const [x,y,z]=triple.map(r=>BigInt(r+1)).sort((a,b)=>Number(a-b));
    const h=z===1n?1n:BigInt(2**(Math.ceil(Math.log2(Number(z)))-1));
    const D=x<h?x*h*h:h**3n+(x-h)*(y-h)*(z-h);
    const n=x*y*z*D,d=h*h;
    const raw=sumTracePairs(triple.map(r=>[r,r]),false);
    assert.ok(raw*d<=W**2n*3n**12n*n);
    stats.diagonalCS++;
    if(x<h)stats.smallest++;else stats.sameShell++;
    bounds.set(key,[n,d]);
    return [n,d];
  }
  for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){
    const direction=i^j,positions=[];
    for(let k=0;k<8;k++)if(k!==i&&k!==j&&k<(k^direction))positions.push([k,k^direction]);
    assert.equal(positions.length,3);
    for(let idx=0;idx<q**6;idx++){
      const d=Array(8).fill(q-1);
      const pairs=positions.map(([s,t],k)=>{
        d[s]=digit(idx,q,2*k);d[t]=digit(idx,q,2*k+1);return [d[s],d[t]];
      });
      const lhs=L[encode(d,q)][0];
      // Transpose on one side of each pair. Same half => one net conjugation.
      const sum6=sumTracePairs(pairs,direction<4);
      assert.equal(lhs*W*W,81n*sum6);
      stats.sixIdentities++;
      for(let m=0;m<4;m++){
        const [x,xd]=f(pairs.map((p,k)=>p[(m>>k)&1]));
        const [y,yd]=f(pairs.map((p,k)=>p[1-((m>>k)&1)]));
        assert.ok(lhs**2n*xd*yd<=S**2n*x*y);
        stats.pairings++;
      }
    }
  }
}
local(A);local(B);local(C);
console.log(JSON.stringify(stats,null,2));
