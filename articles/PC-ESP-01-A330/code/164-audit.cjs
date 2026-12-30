'use strict';
// Second enumeration. Work with unsigned inverse classes, check every row
// before choosing signs, and use the weaker bound 1/r + 3*r/q^2.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const report=JSON.parse(fs.readFileSync(path.join(__dirname,'164-results.json'),'utf8'));
const L=1000000;
const limits=[0,0,0,7,17,33,730,2188];
let reduced=0,scans=0,orbits=new Map();
for(let t=3;t<=7;t++){
 for(let q=2*t-1;q<=limits[t];q++){
   const inv=new Int32Array(q);
   for(let a=1;a<q;a++)if(!inv[a]){
     let b=q,u=0,v=1,c=a;
     while(c){let e=Math.floor(b/c);[b,c]=[c,b-e*c];[u,v]=[v,u-e*v]}
     if(b===1){let z=(u%q+q)%q;assert.equal(a*z%q,1);inv[a]=z;inv[z]=a}
   }
   let non=[],choices=[],cap=new Int32Array(q);
   for(let i=1;i<q;i++){
      if(!inv[i])non.push(i);
      else if(i>=2&&2*i<q)choices.push(i);
      let a=Math.min(i,q-i);
      const top=BigInt(L)*(BigInt(q*q)+BigInt(3*a*a)),bot=BigInt(a*q*q);
      cap[i]=Number((top+bot-1n)/bot);
   }
   if(choices.length<t-1)continue;
   let R=[1];
   function signs(){
      let P=[1];
      function fillNon(k,m,s){
         if(P.length===m){
            if(s%q!==0)return;
            // Check all proper subset sums by subset dynamic programming.
            let subs=[0];
            for(let i=0;i<m;i++){
              let size=subs.length;
              for(let j=0;j<size;j++){
                let x=(subs[j]+P[i])%q;
                if(x===0&&(i<m-1||j!==size-1))return;
                subs.push(x);
              }
            }
            let A=P.map(x=>inv[x]).filter(Boolean).map(x=>P.map(a=>a*x%q).sort((a,b)=>a-b).join(',')).sort()[0];
            orbits.set(q+':'+A,[q,A.split(',').map(Number)]);return;
         }
         for(let j=k;j<non.length;j++){
            P.push(non[j]);fillNon(j+1,m,s+non[j]);P.pop();
         }
      }
      function chooseSign(i,sum){
        if(i===t){
           for(let m=Math.max(6,t);m<=7;m++)if(non.length>=m-t&&q>=2*m-1)fillNon(0,m,sum);
           return;
        }
        for(let b of [inv[R[i]],q-inv[R[i]]]){
           P.push(b);chooseSign(i+1,sum+b);P.pop();
        }
      }
      chooseSign(1,1);
   }
   function testRows(){
      scans++;
      for(let i=t-1;i>0;i--){
        let w=0,x=inv[R[i]];
        for(let j=0;j<t;j++)if(i!==j)w+=cap[x*R[j]%q];
        if(w<L)return;
      }
      reduced++;signs();
   }
   function extend(k,sum){
      const left=t-R.length;
      if(left===0){if(sum>=L)testRows();return}
      for(let j=k;j<=choices.length-left;j++){
         const a=choices[j];
         if(sum+left*cap[a]<L)break;
         R.push(a);extend(j+1,sum+cap[a]);R.pop();
      }
   }
   // When all classes have a neighbour of distance 2, the doubling orbit
   // of 1 must be present. Its length divides t. Otherwise anchor at a missing edge.
   extend(choices[0]===2?1:0,0);
   if(choices[0]===2){
     let x=1,orb=[1];for(let j=0;j<t;j++){
       const z=2*x%q;x=Math.min(z,q-z);if(x===1)break;orb.push(x);
     }
     if(x===1&&t%orb.length===0){
       if(orb.length===t){R=orb;testRows()}
       else {R=[1,2];extend(1,cap[2])}
     }
   }
 }
}
console.error(JSON.stringify({scans,reduced,candidates:orbits.size}));

// Anchor numerator 1 instead of the largest. Use the residue membership test.
// A modular hash is a necessary condition only. Keep every colliding tuple
// via linked lists, and check every possible hit with the uncompressed arrays.
let hits=[],eligible=0,matched=0;
function verify(q,A){
 const m=A.length,level=A.reduce((s,b)=>s+b,0)/q;
 assert.ok(Number.isInteger(level)&&A[0]===1);
 let rstate=1029980211;
 const wt=Array.from({length:q},()=>{rstate^=rstate<<13;rstate^=rstate>>>17;rstate^=rstate<<5;return rstate|0});
 const hash=(bits)=>bits.reduce((s,x,i)=>(s+wt[i]*x)|0,0);
 const goal=hash(new Array(q).fill(level));
 const W=A.map(a=>{
   let period=1;while(period*a%q)period++;
   return Array.from({length:period},(_,r)=>{
     let v=Array.from({length:q},(_,i)=>Number((a*(r+q-i))%q<a));
     assert.equal(v.reduce((s,x)=>s+x,0),a);
     return [hash(v),v];
   });
 });
 let w=W.slice(1).sort((a,b)=>a.length-b.length);
 let half=Math.floor(m/2)-Number(m===6);
 let len=w.slice(0,half).reduce((s,x)=>s*x.length,1);
 let sz=1;while(sz<len)sz*=2;
 const head=new Int32Array(sz).fill(-1),next=new Int32Array(len),key=new Int32Array(len);
 let count=0;
 for(let n=0;n<len;n++){
    let cur=n,h=0;
    for(let j=0;j<half;j++){let i=cur%w[j].length;cur=(cur-i)/w[j].length;h=(h+w[j][i][0])|0}
    const slot=h&(sz-1);next[n]=head[slot];head[slot]=n;key[n]=h;
 }
 const selected=new Array(m-1);
 function visit(j,h){
    if(j===w.length){
      for(let n=head[h&(sz-1)];n>=0;n=next[n]){
        if(key[n]!==h)continue;matched++;
        let cur=n;for(let k=0;k<half;k++){
           let i=cur%w[k].length;cur=(cur-i)/w[k].length;selected[k]=w[k][i][1];
        }
        let ok=true;
        for(let x=0;x<q;x++){
          let s=W[0][0][1][x];for(let v of selected)s+=v[x];
          if(s!==level){ok=false;break}
        }
        if(ok)count++;
      }
      return;
    }
    for(const [weight,v] of w[j]){
      selected[j]=v;visit(j+1,(h-weight)|0);
    }
 }
 visit(half,(goal-W[0][0][0])|0);
 return count;
}
for(const {q,A} of report.results)assert.ok(orbits.has(q+':'+A.join(',')));
for(const [q,A] of orbits.values()){
 const count=verify(q,A);
 if(count)hits.push({q,A,count});
 const row=report.results.find(z=>z.q===q&&z.A.join(',')===A.join(','));
 if(row)eligible++;
 assert.equal(count,row?row.count:0);
}
assert.equal(eligible,report.results.length);
console.log(JSON.stringify({matched,eligible,hits}));
