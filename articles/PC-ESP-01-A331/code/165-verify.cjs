'use strict';
const assert=require('node:assert/strict');
const M=100000;
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function inverse(a,q){for(let i=1;i<q;i++)if(i*a%q===1)return i;return 0}
function caps(q){
 let U=[0];
 for(let r=1;2*r<=q;r++){
   const d=r*(3*q*q-5*r*r);
   const v=Math.floor((M*3*q*q+d-1)/d);
   // Integer cross-multiplication checks the direction of the rounding.
   assert.ok(v*d>=M*3*q*q && (v-1)*d<M*3*q*q);
   U.push(r===1?v:Math.min(v,U[r-1]));
 }
 return U;
}
const bound=[0,0,0,7,17,33,730,2188];
for(let t=3;t<=7;t++){
 let d=bound[t]+1,z=t===3?1:t<=5?2:3;
 assert.ok(z**t+1<d);
 let cap=0;
 for(let r=z+1;r<z+t;r++)cap+=Math.ceil(M*3*d*d/(r*(3*d*d-5*r*r)));
 assert.ok(cap<M);
}

let Q=new Set(),hits=[];
for(let q=15;q<=65;q++)Q.add(q);
let large=0;for(let r=5;r<=11;r++)large+=Math.ceil(M*3*66*66/(r*(3*66*66-5*r*r)));
assert.ok(large<M);
for(let n=4;n<=8;n++)for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++){
   let prod=2**i*3**j*4**(n-i-j);
   for(let v of [prod-1,prod+1])for(let d=1;d*d<=v;d++)if(v%d===0){
     if(d>=66)Q.add(d);if(v/d>=66)Q.add(v/d);
   }
}
const stats={upper:large,moduli:Q.size,checked:0,rowsOK:0,signed:0,minimal:0,orbits:0};
for(let q of [...Q].sort((a,b)=>a-b)){
 let U=caps(q),iv=new Int32Array(q),non=[],classes=[];
 const abs=x=>Math.min(x,q-x);
 for(let a=1;a<q;a++){
   let b=q,c=a,y=0,z=1;while(c){const d=Math.floor(b/c);[b,c]=[c,b-d*c];[y,z]=[z,y-d*z]}
   if(b===1){iv[a]=(y%q+q)%q;assert.equal(a*iv[a]%q,1);if(2*a<q)classes.push(a)}
   else non.push(a);
 }
 const done=new Set(),passed=new Set();
 function processR(R){
   const t=R.length;
   if(t<3||t>8||t<8&&q>bound[t]||8-t>non.length)return;
   stats.checked++;
   for(let i=0;i<t;i++){
     let sum=0;for(let j=0;j<t;j++)if(j!==i)sum+=U[abs(iv[R[i]]*R[j]%q)];
     if(sum<M)return;
   }
   const k=R.slice().sort((a,b)=>a-b).join(',');
   if(passed.has(k))return;
   passed.add(k);stats.rowsOK++;
   assert.equal(R[0],1);
   assert.equal(new Set(R).size,t);
   const A=[];
   function completion(s,start){
     if(A.length===8){
       if(s%q)return;stats.signed++;
       // Zero-sum proper subsets reduce to sizes 2, 3 or 4.
       for(let i=0;i<8;i++)for(let j=0;j<i;j++){
         const v=A[i]+A[j];if(v%q===0)return;
         for(let k=0;k<j;k++){
            const u=v+A[k];if(u%q===0)return;
            for(let l=0;l<k;l++)if((u+A[l])%q===0)return;
         }
       }
       stats.minimal++;
       const key=A.filter(a=>iv[a]).map(a=>A.map(b=>b*iv[a]%q).sort((x,y)=>x-y).join(',')).sort()[0];
       if(!done.has(key)){done.add(key);hits.push([q,key.split(',').map(Number)]);stats.orbits++}
       return;
     }
     if(A.length===7){
       const a=(q-s%q)%q;
       if(a&&a>start&&!iv[a]){A.push(a);completion(s+a,a);A.pop()}
       return;
     }
     for(let a of non)if(a>start){A.push(a);completion(s+a,a);A.pop()}
   }
   for(let mask=0;mask<2**(t-1);mask++){
      A.length=0;A.push(1);let s=1;
      for(let i=1;i<t;i++){let a=iv[R[i]];if((mask>>(i-1))&1)a=q-a;A.push(a);s+=a}
      completion(s,0);
   }
 }
 if(q<=65){
    const R=[1];
    function extend(i){
       if(R.length>=3)processR(R);
       if(R.length<8)for(let j=i;j<classes.length;j++){
         R.push(classes[j]);extend(j+1);R.pop();
       }
    }
    extend(1);
 }else{
    const factors=[2,3,4].filter(x=>iv[x]);
    const cycles=new Map(),R=[1];
    function getCycles(){
      let x=R[R.length-1];
      for(let r of factors){
        let y=abs(x*r%q);
        if(y===1){
            assert.ok(R.length>=4);
            cycles.set(R.slice().sort((a,b)=>a-b).join(','),R.slice());
        }else if(R.length<8&&!R.includes(y)){
            R.push(y);getCycles();R.pop();
        }
      }
    }
    getCycles();
    const fours=[...cycles.values()].filter(C=>C.length===4);
    function grow(S){
       processR(S);if(S.length===8)return;
       for(let x of S.slice())for(let r of factors){
         let y=abs(x*iv[r]%q);if(S.includes(y))continue;
         S.push(y);grow(S);S.pop();
       }
    }
    for(let C of cycles.values())grow(C.slice());
    // Two components require two disjoint 4-cycles.
    for(let C of fours)for(let D of fours)for(let a of classes){
       let B=D.map(x=>abs(x*a%q));if(B.every(x=>!C.includes(x)))processR(C.concat(B));
    }
 }
}

// Two necessary Fourier equations in a prime field. All compatible triples
// are retained. No compatible pair means no covering for this representative.
function sieve(q,A){
  let L=1+q*Math.ceil(20000000/q);
  function prime(n){for(let i=2;i*i<=n;i++)if(n%i===0)return false;return n>=2}
  while(!prime(L))L+=q;
  assert.ok(L*L*4<Number.MAX_SAFE_INTEGER);
  function pow(a,e){let b=1;while(e){if(e%2)b=b*a%L;a=a*a%L;e=Math.floor(e/2)}return b}
  let z;
  for(let i=2;i<L;i++){
    z=pow(i,(L-1)/q);let n=1,y=z;while(y!==1){y=y*z%L;n++}
    if(n===q)break;
  }
  assert.equal(pow(z,q),1);for(let i=1;i<q;i++)assert.notEqual(pow(z,i),1);
  const w=Array.from({length:q},(_,i)=>pow(z,i));
  assert.equal(A[0],1);assert.equal(q%2,1);
  let rows=[];
  for(let a of A.slice(1)){
    let coords=[1,2].map(k=>{
       let v=0;for(let j=0;j<a;j++)v=(v+w[(k*Math.floor(j*q/a))%q])%L;
       return Int32Array.from(w,(_,r)=>v*w[k*r%q]%L);
    });
    if(gcd(q,a)===1)rows.push(coords);
    else for(let v of coords)assert.ok(v.every(x=>x===0));
  }
  // Numerator 1 at shift zero contributes (1,1).
  function sumKeys(B,neg){
    const v=new Float64Array(q**B.length);
    let n=0;
    function visit(i,x,y){
      if(i===B.length){v[n++]=(x%L)*L+y%L;return}
      const [a,b]=B[i];
      for(let r=0;r<q;r++)visit(i+1,x+neg*a[r],y+neg*b[r]);
    }
    const start=neg===1?0:(B.length+1)*L-1;
    visit(0,start,start);assert.equal(n,v.length);v.sort();return v;
  }
  const S=sumKeys(rows.slice(0,3),1),T=sumKeys(rows.slice(3),-1);
  let i=0,j=0;while(i<S.length&&j<T.length){
    if(S[i]===T[j])throw Error('Fourier survivor: needs further tests');
    if(S[i]<T[j])i++;else j++;
  }
  return {q,A,L,z,left:S.length,right:T.length,compatible:false};
}
function powers(q,A){
 assert.equal(q,255);assert.deepEqual(A,Array.from({length:8},(_,i)=>2**i));
 let V=A.slice().reverse().map(a=>Array.from({length:q},(_,r)=>{
   let v=0n;for(let j=0;j<a;j++)v|=1n<<BigInt((Math.floor(j*q/a)+r)%q);
   return v;
 }));
 let found=[];
 function tile(R,covered){
    if(R.length===8){assert.equal(covered,(1n<<255n)-1n);found.push(R);return}
    for(let r=0;r<q;r++)if(!(V[R.length][r]&covered))tile([...R,r],covered|V[R.length][r]);
 }
 tile([0],V[0][0]);
 assert.deepEqual(found,[Array.from({length:8},(_,i)=>(256-2**i)%255)]);
 return {q,A,compatible:true,shiftsDescending:found[0]};
}
const results=hits.map(([q,A])=>q===255?powers(q,A):sieve(q,A));
assert.equal(results.filter(x=>x.compatible).length,1);
console.log(JSON.stringify({stats,results},null,2));