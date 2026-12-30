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
const stats={planeIdentities:0,pauliFourth:0,orderedTuples:0,complexTuples:0,directPauliChecks:0,unequalChecks:0,rankChecks:0};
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
  for(let r=1;r<=q;r++){
    const fourth=wr.reduce((s,row)=>s+norm(row[r-1])**2n,0n);
    const x=BigInt(r),m=BigInt(2**(Math.floor(Math.log2(r))+1));
    const gn=m*x**4n+x**5n+(m-x)**5n,gd=2n*m*x**4n;
    assert.ok(fourth*gd<=BigInt(q)*x**3n*gn*3n**8n);
    stats.pauliFourth++;
  }
  for(const F of planes)for(let idx=0;idx<q**4;idx++){
    const d=Array(8).fill(q-1);
    F.forEach((i,k)=>d[i]=digit(idx,q,k));
    const expected=sum(q*q,w=>product(F.map(i=>i<4?wr[w][d[i]]:cj(wr[w][d[i]]))));
    assert.equal(expected[1],0n);
    for(let j=0;j<8;j++)if(!F.includes(j)){
      for(let r=1;r<=q;r++){
        d[j]=r-1;
        assert.equal(L[encode(d,q)][0]*BigInt(q),expected[0]*BigInt(r)*3n**8n);
        stats.planeIdentities++;
      }
      d[j]=q-1;
    }
  }
  for(let i=0;i<q**8;i++){
    const r=vec(8,j=>digit(i,q,j)+1);
    const best=Math.min(...bases.map(f=>r[f[0]]*r[f[1]]*r[f[2]]*r[f[3]]));
    assert.ok(L[i][0]<=BigInt(best)*S);
    stats.rankChecks++;
  }
  return {q,U,amps,L};
}
function pair(a,b){
  const q=Math.min(a.q,b.q),D=a.q*b.q;
  const lift=(i,Q)=>encode(vec(8,j=>digit(i,q,j)),Q);
  const K=prefix(vec(q**8,i=>mul(a.amps[lift(i,a.q)],b.amps[lift(i,b.q)])),q);
  const N=prefix(gamma(q),q);
  const X=vec(q,r=>vec(D,x=>sum(r+1,k=>mul(a.U[Math.floor(x/b.q)][k],b.U[x%b.q][k]))));
  const M=vec(D*D,w=>{
    const x=w%D,z=Math.floor(w/D);
    return vec(q,r=>vec(q,s=>sum(D,i=>
      scale(mul(cj(X[r][i^x]),X[s][i]),odd(i&z)?-1n:1n))));
  });
  for(let i=0;i<K.length;i++){
    const k2=norm(K[i]);
    assert.ok(k2<=a.L[lift(i,a.q)][0]*b.L[lift(i,b.q)][0]);
    assert.ok(32n**2n*k2<=(63n*N[i][0]*S)**2n);
    stats.orderedTuples++;
    if(K[i][1]!==0n)stats.complexTuples++;
    if(q===2||i%257===0||i%131===1||i===K.length-1){
      const r=vec(8,j=>digit(i,q,j));
      const direct=sum(D*D,w=>product(vec(4,j=>M[w][r[j]][r[j+4]])));
      assert.deepEqual(direct,scale(K[i],BigInt(D)));
      stats.directPauliChecks++;
      if(a.q!==b.q)stats.unequalChecks++;
    }
  }
}
const aa=local(A),bb=local(B),cc=local(C);
pair(aa,bb);pair(cc,aa);pair(bb,cc);
assert.ok(stats.complexTuples>0);
console.log(JSON.stringify(stats,null,2));
