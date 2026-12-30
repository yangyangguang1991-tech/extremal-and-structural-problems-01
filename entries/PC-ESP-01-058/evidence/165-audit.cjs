'use strict';
// Independent enumeration: collect ordered cycle words first, choose an anchor
// and complete by arbitrary classes, without any assumption about connectivity.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const initial=JSON.parse(fs.readFileSync(path.join(__dirname,'165-results.json'),'utf8'));
const search=new Map(),found=new Map();
for(let q=15;q<=65;q++)search.set(q,new Map([['1',[1]]]));
const gcd=(x,y)=>y?gcd(y,x%y):x;
function word(prefix){
 const n=prefix.length,product=prefix[n-1];
 if(n>=5){
  for(let N of [product-1,product+1])
  for(let div=1;div*div<=N;div++)if(N%div===0)for(let q of [div,N/div]){
     if(q<66)continue;
     const cycle=prefix.slice(0,-1).map(y=>Math.min(y%q,q-y%q)).sort((a,b)=>a-b);
     if(new Set(cycle).size!==cycle.length)continue;
     if(!search.has(q))search.set(q,new Map());
     search.get(q).set(cycle.join(','),cycle);
  }
 }
 if(n<=8)for(let z of [2,3,4])word(prefix.concat(product*z));
}
word([1]);
const M=100000,stats={moduli:search.size,bases:0,leaves:0,passed:0};
const max=[0,0,0,7,17,33,730,2188,65537];
for(const [q,cycles]of search){
 let iv=new Int32Array(q),weights=new Int32Array(q),non=[],classes=[];
 let A=BigInt(q)**2n;
 for(let a=1;2*a<=q;a++){
   const D=BigInt(a)*A;
   weights[a]=weights[q-a]=Number((BigInt(M)*(A+3n*BigInt(a*a))+D-1n)/D);
   if(a>1)assert.ok(weights[a]<=weights[a-1]);
 }
 let phi=0;for(let a=1;a<q;a++)if(gcd(q,a)===1)phi++;
 for(let a=1;a<q;a++)if(gcd(q,a)!==1)non.push(a);
 else{
   if(a<q/2)classes.push(a);
   if(iv[a])continue;
   let y=1,b=a;
   for(let e=phi-1;e>0;e=Math.floor(e/2)){if(e%2)y=y*b%q;b=b*b%q}
   assert.equal(y*a%q,1);
   iv[a]=y;iv[y]=a;
 }
 let seenClasses=new Set(),bases=new Set();
 function submit(R){
   stats.leaves++;
   const t=R.length;
   for(let j=t-1;j>0;j--){
      let z=0;for(let i=0;i<t;i++)if(i!==j)z+=weights[iv[R[j]]*R[i]%q];
      if(z<M)return;
   }
   let key=R.slice().sort((a,b)=>a-b).join(',');
   if(seenClasses.has(key))return;
   seenClasses.add(key);stats.passed++;
   let a=[1];
   function testSum(start,s){
     if(a.length===8){
       if(s%q)return;
       // Check all 254 nonempty proper subsets without reducing their sizes.
       let T=[0];
       for(let i=0;i<8;i++){
         let h=T.length;
         for(let j=0;j<h;j++){
           let v=(T[j]+a[i])%q;
           if(v===0&&(i<7||j<h-1))return;
           T.push(v);
         }
       }
       let b=a.slice(0,t).map(y=>a.map(v=>v*iv[y]%q).sort((x,y)=>x-y).join(',')).sort()[0];
       found.set(q+':'+b,[q,b.split(',').map(Number)]);return;
     }
     for(let j=start;j<=non.length-(8-a.length);j++){
       a.push(non[j]);testSum(j+1,s+non[j]);a.pop();
     }
   }
   function chooseSigns(i,s){
     if(i===t){testSum(0,s);return}
     const b=iv[R[i]];
     for(let x of [b,q-b]){a.push(x);chooseSigns(i+1,s+x);a.pop()}
   }
   chooseSigns(1,1);
 }
 for(const cyc of cycles.values()){
   let best=Infinity,base;
   for(let x of cyc){
     let row=cyc.map(y=>iv[x]*y%q).map(b=>Math.min(b,q-b)).sort((a,b)=>a-b);
     const score=row.slice(1).reduce((a,v)=>a+weights[v],0);
     if(score<best){base=row;best=score}
   }
   const code=base.join(',');if(bases.has(code))continue;
   bases.add(code);stats.bases++;
   const choices=classes.filter(x=>!base.includes(x));
   for(let t=Math.max(3,base.length);t<=8;t++){
     if(max[t]<q||non.length<8-t)continue;
     function extend(k,score){
       const left=t-base.length;
       if(!left){if(score>=M)submit(base);return}
       for(let i=k;i<=choices.length-left;i++){
         const x=choices[i];if(score+left*weights[x]<M)break;
         let high=score;for(let j=i;j<i+left;j++)high+=weights[choices[j]];
         if(high<M)break;
         base.push(x);extend(i+1,score+weights[x]);base.pop();
       }
     }
     extend(0,best);
   }
 }
}
for(let {q,A} of initial.results)assert.ok(found.has(q+':'+A.join(',')));

// The sum of unit-period (full q) indicators must be periodic with period d.
// Project the cyclic first differences at displacement d onto two linear
// functionals modulo 2^32. Retain every triple, including all hash collisions.
function check(q,A){
 const us=A.filter(a=>gcd(a,q)===1),other=A.filter(a=>gcd(a,q)>1);
 assert.ok(other.length<=1&&us[0]===1);
 const step=other.length?q/gcd(other[0],q):1;
 let seed=0x163498ab;
 const draw=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed|0};
 const u=Array.from({length:q},draw),v=Array.from({length:q},draw);
 const W=us.map(a=>Array.from({length:q},(_,r)=>{
   let X=0,Y=0;
   for(let i=0;i<q;i++){
     let k=Number((a*(q+r-i))%q<a)-Number((a*(2*q+r-i-step))%q<a);
     X=(X+k*u[i])|0;Y=(Y+k*v[i])|0;
   }
   return [X,Y];
 }));
 let len=q*q*q,size=1;while(size<len)size*=2;
 const head=new Int32Array(size).fill(-1),nx=new Int32Array(len),X=new Int32Array(len),Y=new Int32Array(len);
 let n=0;
 for(let a of W[1])for(let b of W[2])for(let c of W[3]){
   let i=X[n]=(a[0]+b[0]+c[0])|0;Y[n]=(a[1]+b[1]+c[1])|0;
   const slot=i&(size-1);nx[n]=head[slot];head[slot]=n++;
 }
 function visit(i,x,y){
   if(i===W.length){
     for(let k=head[x&(size-1)];k>=0;k=nx[k])assert.ok(X[k]!==x||Y[k]!==y);
     return;
   }
   for(let r of W[i])visit(i+1,(x-r[0])|0,(y-r[1])|0);
 }
 visit(4,-W[0][0][0]|0,-W[0][0][1]|0);
 return {q,A,step,zeroPairs:0};
}
function standard(q,A){
 assert.equal(q,255);assert.deepEqual(A,[1,2,4,8,16,32,64,128]);
 let free=new Uint8Array(q).fill(1),shifts=[];
 for(let b of A.slice().reverse()){
   let possible=[];
   for(let r=0;r<(b===128?1:q);r++){
     let support=[];
     for(let j=0;j<q;j++)if((b*(q+r-j))%q<b)support.push(j);
     assert.equal(support.length,b);
     if(support.every(x=>free[x]))possible.push([r,support]);
   }
   assert.equal(possible.length,1);let [r,S]=possible[0];
   shifts.push(r);for(let i of S)free[i]=0;
 }
 assert.ok(free.every(x=>x===0));
 assert.deepEqual(shifts,initial.results.find(x=>x.q===255).shiftsDescending);
 return {q,A,shifts};
}
const results=[...found.values()].map(([q,A])=>q===255?standard(q,A):check(q,A));
console.log(JSON.stringify({stats,results},null,2));