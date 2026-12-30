'use strict';
const assert=require('node:assert/strict');
const gcd=(a,b)=>b?gcd(b,a%b):a;
const report=[];
for(let m=17;m<=20;m++){
   const q=2**m-1,units=Array(m-1).fill(0),counts=Array(m-1).fill(0);
   const examples=Array(m-1).fill(0),seen=new Uint8Array(q);
   for(let u=1;u<q;u++){
      if(gcd(u,q)!==1)continue;
      let c=0;for(let x=u;x;x&=x-1)c++;
      units[c-1]++;
      if(seen[u])continue;
      let z=u,total=0;
      for(let i=0;i<m;i++){
         assert.equal(seen[z],0);
         seen[z]=1;total+=z;z=(2*z)%q;
      }
      assert.equal(z,u);assert.equal(total,c*q);
      counts[c-1]++;if(!examples[c-1])examples[c-1]=u;
   }
   assert.deepEqual(units,counts.map(t=>t*m));
   assert.deepEqual(counts,counts.slice().reverse());
   let odd=m;while(odd%2===0)odd/=2;assert.equal(2*counts[1],odd-1);
   // Independent nonrecursive inclusion-exclusion over prime divisors.
   const primes=[];let b=q;
   for(let p=2;p<=b;p++)if(b%p===0){
     primes.push(p);while(b%p===0)b/=p;
   }
   let tot=q;for(let p of primes)tot=tot/p*(p-1);
   const viaMultiples=Array(m-1).fill(0);
   for(let c=1,t=1;c<m;c++){
      t=t*(m-c+1)/c;viaMultiples[c-1]=t;
   }
   for(let mask=1;mask<2**primes.length;mask++){
      let d=1,sign=1;
      for(let i=0;i<primes.length;i++)if(mask>>i&1){d*=primes[i];sign=-sign}
      for(let v=d;v<q;v+=d){
         const j=v.toString(2).split('1').length-2;
         viaMultiples[j]+=sign;
      }
   }
   assert.deepEqual(units,viaMultiples);
   const classes=counts.reduce((a,b)=>a+b);
   assert.equal(classes*m,tot);
   for(let c=1;c<m;c++){
      let u=examples[c-1];if(!u)continue;
      let v=1;while(v*u%q!==1)v++;
      const profile=new Uint8Array(q);
      for(let j=0;j<m;j++){
         let a=2**(m-1-j)*u%q,r=q-2**j*v%q;
         for(let i=0;i<a;i++)profile[(r+Math.floor(i*q/a))%q]++;
      }
      for(let x of profile)if(x!==c)throw Error('bad cover');
   }
   report.push({m,q,primes,tot,classes,counts,examples});
}
console.log(JSON.stringify(report,null,2));
