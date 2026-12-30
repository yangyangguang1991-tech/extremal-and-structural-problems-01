'use strict';
const assert=require('node:assert/strict');
const M=1000000;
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
const survivors=[],summaries=[];
for(const m of [6,7]){
 const stat={m,signs:0,tuples:0,minimal:0,allRows:0,orbits:0};
 for(let q=2*m-1;q<=bound[m];q++){
   // At most floor(q/2) different classes up to sign.
   const iv=new Int32Array(q);
   for(let a=1;a<q;a++)if(!iv[a]&&gcd(a,q)===1){
      let b=inverse(a,q);iv[a]=b;iv[b]=a;
   }
   let U=caps(q),seen=new Set();
   const non=[];for(let i=1;i<q;i++)if(!iv[i])non.push(i);
   for(let t=3;t<=m;t++){
     if(q>bound[t]||non.length<m-t)continue;
     const units=[1],rest=[],R=[];
     function accept(){
       stat.tuples++;
       const A=units.concat(rest);
       assert.equal(A.length,m);
       // Total sum is zero. For m <= 7 only pairs and triples need checking.
       for(let i=0;i<m;i++)for(let j=0;j<i;j++){
          let s=A[i]+A[j];if(s===q)return;
          for(let k=0;k<j;k++)if((s+A[k])%q===0)return;
       }
       stat.minimal++;
       for(let a of units){
         let sum=0;
         for(let b of units)if(a!==b){
            const v=a*iv[b]%q;sum+=U[Math.min(v,q-v)];
         }
         if(sum<M)return;
       }
       stat.allRows++;
       let key=units.map(a=>A.map(b=>iv[a]*b%q).sort((x,y)=>x-y).join(',')).sort()[0];
       if(seen.has(key))return;
       seen.add(key);stat.orbits++;survivors.push([m,q,key.split(',').map(Number)]);
     }
     function fillNon(start,left,sum){
        if(left===1){
           let b=(q-sum%q)%q;
           if(!b||iv[b]||b<=(start?non[start-1]:0))return;
           rest.push(b);accept();rest.pop();return;
        }
        for(let i=start;i<=non.length-left;i++){
           rest.push(non[i]);fillNon(i+1,left-1,sum+non[i]);rest.pop();
        }
     }
     function fillSigns(score){
       let k=R.length;
       for(let mask=0;mask<(1<<k);mask++){
         stat.signs++;
         units.length=1;let sum=1;
         for(let i=0;i<k;i++){
            const b=(mask>>i&1)?q-iv[R[i]]:iv[R[i]];units.push(b);sum+=b;
         }
         if(t<m){fillNon(0,m-t,sum);continue}
         let b=(q-sum%q)%q;if(!b||!iv[b])continue;
         let r=Math.min(iv[b],q-iv[b]);
         if(r<=R[k-1]||score+U[r]<M)continue;
         units.push(b);accept();
       }
     }
     function choose(start,left,score){
       if(left===(t===m?1:0)){fillSigns(score);return}
       for(let r=start;r+left-1<=Math.floor(q/2);r++){
          let ub=score;for(let j=0;j<left;j++)ub+=U[r+j];
          if(ub<M)break;
          if(!iv[r])continue;
          R.push(r);choose(r+1,left-1,score+U[r]);R.pop();
       }
     }
     // If every unit class has a ratio-2 neighbour, then division by 2
     // permutes those classes. The common orbit length divides t.
     let allow2=(q%2===1&&((2**t-1)%q===0||(2**t+1)%q===0));
     choose(allow2?2:3,t-1,0);
   }
 }
 summaries.push(stat);
}

// The first (largest numerator) set is anchored at shift zero.
// Each residue is one base-8 digit. Sums of at most 7 indicators have no carries.
function shiftCount(q,values){
 const A=values.slice().sort((a,b)=>b-a),m=A.length,tot=A.reduce((a,b)=>a+b,0);
 assert.equal(tot%q,0);
 const c=tot/q,ones=((1n<<BigInt(3*q))-1n)/7n;
 const W=A.map(a=>{
   const d=q/gcd(q,a);
   return Array.from({length:d},(_,r)=>{
     let x=0n;
     for(let j=0;j<a;j++)x|=1n<<BigInt(3*((Math.floor(j*q/a)+r)%q));
     return x;
   });
 });
 let count=0;
 if(c===1){
    function tile(i,v){
       if(i===m){assert.equal(v,ones);count++;return}
       for(let z of W[i])if(!(z&v))tile(i+1,v|z);
    }
    tile(1,W[0][0]);
 }else{
    const table=new Map(),split=1+Math.floor((m-1)/2);
    function collect(i,v){
       if(i===split){table.set(v,(table.get(v)||0)+1);return}
       for(let z of W[i])collect(i+1,v+z);
    }
    function match(i,v){
       if(i===m){count+=table.get(v)||0;return}
       for(let z of W[i])match(i+1,v-z);
    }
    collect(1,W[0][0]);
    match(split,BigInt(c)*ones);
 }
 return {c,count};
}
const results=survivors.map(([m,q,A])=>({m,q,A,...shiftCount(q,A)}));
const hits=results.filter(row=>row.count);
assert.equal(hits.length,2);
for(let i=0;i<2;i++){
 const {m,q,A,count}=hits[i];assert.equal(m,6+i);assert.equal(q,2**m-1);
 assert.equal(count,1);
 assert.deepEqual(A,Array.from({length:m},(_,k)=>2**k));
 const C=new Int32Array(q);
 for(let k=1;k<=m;k++){
   let a=2**(m-k),r=(q+1-2**(k-1))%q;
   for(let j=0;j<a;j++)C[(r+Math.floor(j*q/a))%q]++;
 }
 assert.ok(C.every(x=>x===1));
}
console.log(JSON.stringify({summaries,results},null,2));
