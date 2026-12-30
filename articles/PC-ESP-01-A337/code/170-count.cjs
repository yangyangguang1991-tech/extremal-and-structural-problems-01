'use strict';
const assert=require('node:assert/strict');
const gcd=(a,b)=>b?gcd(b,a%b):a;
const report=[];
for(let m=16;m<=16;m++){
 const q=2**m-1,occupied=new Uint8Array(q),shifts=[],A=[];
 for(let i=0;i<m;i++){
   const a=2**(m-1-i),candidates=[];A.push(a);
   const step=Math.floor(q/a);
   for(let r=0;r<(i?q:1);r++){
     if(occupied[r]||a>1&&occupied[(r+step)%q])continue;
     let ok=true;
     for(let k=0;k<a;k++){
       const x=(r+Math.floor(k*q/a))%q;
       assert.ok(a*(q+r-x)%q<a);
       if(occupied[x]){ok=false;break}
     }
     if(ok)candidates.push(r);
   }
   assert.deepEqual(candidates,[(q+1-2**i)%q]);
   const r=candidates[0];shifts.push(r);
   for(let j=0;j<a;j++)occupied[(r+Math.floor(j*q/a))%q]++;
 }
 assert.ok(occupied.every(x=>x===1));
 const all=Array(m-1).fill(0),byOrbit=Array(m-1).fill(0),seen=new Set();
 for(let u=1;u<q;u++){
   if(gcd(q,u)>1)continue;
   const H=A.map(x=>x*u%q);
   assert.equal(new Set(H).size,m);
   const sum=H.reduce((s,x)=>s+x,0);
   const c=u.toString(2).split('1').length-1;
   assert.equal(sum,q*c);
   all[c-1]++;
   const key=H.slice().sort((x,y)=>x-y).join(',');
   if(seen.has(key))continue;
   seen.add(key);byOrbit[c-1]++;
   // Check equivalence of the phase parameters under rotation by
   // grouping in numerator order. Consecutive rotations give the same pairs.
   let b=q,d=u,v=0,w=1;while(d){let n=Math.floor(b/d);[b,d]=[d,b-n*d];[v,w]=[w,v-n*w]}
   v=(v+q)%q;assert.equal(v*u%q,1);
   const r=A.map((_,i)=>(q-2**i*v%q)%q);
   const inv=(q+1)/2;
   for(let i=0;i<m;i++){
     assert.equal(A[i]*(2*u%q)%q,H[(i+m-1)%m]);
     assert.equal((q-2**i*(v*inv%q)%q)%q,r[(i+m-1)%m]);
   }
 }
 assert.deepEqual(all,byOrbit.map(x=>x*m));
 assert.deepEqual(byOrbit,byOrbit.slice().reverse());
 // Verify the actual coverage of one representative of each multiplicity.
 const samples=[];
 for(let c=1;c<m;c++){
   const code=[...seen].find(key=>key.split(',').reduce((s,x)=>s+Number(x),0)===q*c);
   if(!code){assert.equal(byOrbit[c-1],0);continue}
   const u=Number(code.split(',')[0]);let v=1;while(u*v%q!==1)v++;
   const mult=new Uint8Array(q);
   for(let i=0;i<m;i++){
      const a=A[i]*u%q,r=(q-2**i*v%q)%q;
      for(let j=0;j<a;j++)mult[(r+Math.floor(j*q/a))%q]++;
   }
   assert.ok(mult.every(x=>x===c));samples.push([c,u]);
 }
 report.push({m,q,A,shifts,byOrbit,classes:seen.size,withoutQuotientByTranslation:q*seen.size,samples});
}
console.log(JSON.stringify(report,null,2));
