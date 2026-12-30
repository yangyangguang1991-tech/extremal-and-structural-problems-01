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

// An anchored row with neither distance 2 nor 3 would have all
// the other inverse classes >= 4. Check every modulus 66..2047.
let noSmallChecked=0;
for(let q=66;q<2048;q++){
 const iv=new Int32Array(q),w=new Int32Array(q),choices=[];
 for(let a=1;a<q;a++){
   let b=q,c=a,y=0,z=1;while(c){let k=Math.floor(b/c);[b,c]=[c,b-k*c];[y,z]=[z,y-k*z]}
   if(b===1){iv[a]=(y%q+q)%q;if(2*a<q&&a>=4)choices.push(a)}
   const r=Math.min(a,q-a),den=r*q*q,num=M*(q*q+3*r*r);
   w[a]=Math.floor((num+den-1)/den);
   assert.ok(w[a]*den>=num);
   if(a>1&&2*a<=q)assert.ok(w[a]<=w[a-1]);
 }
 const R=[1];
 function growBad(start,sum){
   if(R.length===7){
      const a=R[6];let upper=w[2]+w[3];
      for(let i=0;i<6;i++)upper+=w[iv[a]*R[i]%q];
      if(upper<M)return;
   }
   if(sum>=M){
      noSmallChecked++;
      let possible=true;
      for(let a of R.slice(1)){
        let s=0;for(let b of R)if(a!==b)s+=w[iv[a]*b%q];
        if(s<M){possible=false;break}
      }
      assert.ok(!possible);
   }
   if(R.length===9)return;
   for(let i=start;i<choices.length;i++){
     let ub=sum;
     for(let j=i;j<choices.length&&j<i+9-R.length;j++)ub+=w[choices[j]];
     if(ub<M)break;
     R.push(choices[i]);growBad(i+1,sum+w[choices[i]]);R.pop();
   }
 }
 growBad(0,0);
}
let Q=new Set(),hits=[];
for(let q=17;q<=65;q++)Q.add(q);
for(let n=4;n<=9;n++)for(let i=0;i<=n;i++){
   let prod=2**i*3**(n-i);
   for(let v of [prod-1,prod+1])for(let d=1;d*d<=v;d++)if(v%d===0){
     if(d>=66)Q.add(d);if(v/d>=66)Q.add(v/d);
   }
}
const stats={noSmallChecked,moduli:Q.size,checked:0,rowsOK:0,signed:0,minimal:0,orbits:0};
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
   if(t<3||t>9||t<=7&&q>bound[t]||9-t>non.length)return;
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
     if(A.length===9){
       if(s%q)return;stats.signed++;
       // Zero-sum proper subsets reduce to sizes 2, 3 or 4.
       for(let i=0;i<9;i++)for(let j=0;j<i;j++){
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
     if(A.length===8){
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
       if(R.length<9)for(let j=i;j<classes.length;j++){
         R.push(classes[j]);extend(j+1);R.pop();
       }
    }
    extend(1);
 }else{
    const factors=[2,3].filter(x=>iv[x]);
    const cycles=new Map(),R=[1];
    function getCycles(){
      let x=R[R.length-1];
      for(let r of factors){
        let y=abs(x*r%q);
        if(y===1){
            assert.ok(R.length>=4);
            cycles.set(R.slice().sort((a,b)=>a-b).join(','),R.slice());
        }else if(R.length<9&&!R.includes(y)){
            R.push(y);getCycles();R.pop();
        }
      }
    }
    getCycles();
    const fours=[...cycles.values()].filter(C=>C.length===4);
    function grow(S){
       processR(S);if(S.length===9)return;
       for(let x of S.slice())for(let r of factors){
         let y=abs(x*iv[r]%q);if(S.includes(y))continue;
         S.push(y);grow(S);S.pop();
       }
    }
    for(let C of cycles.values())grow(C.slice());
    // If there are two cycles, one has length 4 and the other 4 or 5.
    for(let C of fours)for(let D of cycles.values())if(D.length<=5)for(let a of classes){
       let B=D.map(x=>abs(x*a%q));if(B.every(x=>!C.includes(x)))grow(C.concat(B));
    }
 }
}

// For each survivor the inverse classes form a single doubling cycle.
// A row sum <17/16 forces every doubling edge to have positive sign
// by the three-term phase lemma in the proof.
const results=hits.map(([q,A])=>{
 const abs=x=>Math.min(x,q-x);
 const U=caps(q),X=A.filter(a=>gcd(a,q)===1).map(a=>inverse(a,q));
 let x=1,orbit=[],signs=[],maxUpper=0;
 do{
   let y=X.find(v=>abs(v)===x);
   assert.ok(y&&orbit.length<X.length);orbit.push(y);
   let S=0;for(let u of X)if(u!==y)S+=U[abs(u*inverse(y,q)%q)];
   assert.ok(16*S<17*M);maxUpper=Math.max(S,maxUpper);
   signs.push(X.includes(2*y%q)?1:-1);
   x=abs(2*x%q);
 }while(x!==1);
 assert.equal(orbit.length,X.length);
 assert.equal(new Set(orbit).size,X.length);
 const kept=signs.every(s=>s===1);
 if(kept){assert.equal(q,511);assert.deepEqual(A,Array.from({length:9},(_,i)=>2**i))}
 return {q,A,orbit,signs,maxUpper,kept};
});
assert.equal(results.filter(r=>r.kept).length,1);
const shifts=[],unused=new Uint8Array(511).fill(1);
for(let a=256;a>=1;a/=2){
 const possible=[];
 for(let r=0;r<(a===256?1:511);r++){
   let Y=Array.from({length:a},(_,j)=>(r+Math.floor(j*511/a))%511);
   if(Y.every(i=>unused[i]))possible.push([r,Y]);
 }
 assert.equal(possible.length,1);shifts.push(possible[0][0]);
 for(let x of possible[0][1])unused[x]=0;
}
assert.deepEqual(shifts,Array.from({length:9},(_,i)=>(512-2**i)%511));
assert.ok(unused.every(x=>x===0));
console.log(JSON.stringify({stats,results,shifts},null,2));
