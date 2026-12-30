'use strict';
// Independent enumeration: collect ordered cycle words first, choose an anchor
// and complete by arbitrary classes, without any assumption about connectivity.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const initial=JSON.parse(fs.readFileSync(path.join(__dirname,'166-results.json'),'utf8'));
const search=new Map(),found=new Map();
for(let q=17;q<=257;q++)search.set(q,q<=65?new Map([['1',[1]]]):new Map());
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
 if(n<=9)for(let z of [2,3,4])word(prefix.concat(product*z));
}
word([1]);
const M=100000,stats={badRows:0,moduli:search.size,bases:0,leaves:0,passed:0};
const max=[0,0,0,7,17,33,730,2188,65537,262145];
for(const [q,cycles]of search){
 let iv=new Int32Array(q),weights=new Int32Array(q),non=[],classes=[];
 let A=BigInt(q)**2n;
 for(let a=1;2*a<=q;a++){
   const D=BigInt(a)*(3n*A-5n*BigInt(a*a));
   const w=Number((BigInt(M)*3n*A+D-1n)/D);
   weights[a]=weights[q-a]=a===1?w:Math.min(w,weights[a-1]);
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
 if(q>=66&&q<258){
   // A row missing all three distances 2,3,4 would have only links >= 5.
   const Z=[1],C=classes.filter(x=>x>=5);
   function gap(k,score){
     if(score>=M){
       stats.badRows++;
       let fails=false;
       for(let a of Z){
          let S=0;for(let b of Z)if(a!==b)S+=weights[iv[a]*b%q];
          if(S<M){fails=true;break}
       }
       assert.ok(fails);
     }
     if(Z.length===9)return;
     for(let i=k;i<C.length;i++){
       let best=score;for(let j=i;j<C.length&&j<i+9-Z.length;j++)best+=weights[C[j]];
       if(best<M)break;Z.push(C[i]);gap(i+1,score+weights[C[i]]);Z.pop();
     }
   }
   gap(0,0);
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
     if(a.length===9){
       if(s%q)return;
       // Check all 510 nonempty proper subsets without reducing their sizes.
       let T=[0];
       for(let i=0;i<9;i++){
         let h=T.length;
         for(let j=0;j<h;j++){
           let v=(T[j]+a[i])%q;
           if(v===0&&(i<8||j<h-1))return;
           T.push(v);
         }
       }
       let b=a.slice(0,t).map(y=>a.map(v=>v*iv[y]%q).sort((x,y)=>x-y).join(',')).sort()[0];
       found.set(q+':'+b,[q,b.split(',').map(Number)]);return;
     }
     for(let j=start;j<=non.length-(9-a.length);j++){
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
   for(let t=Math.max(3,base.length);t<=9;t++){
     if(max[t]<q||non.length<9-t)continue;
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

assert.equal(found.size,initial.results.length);
// Independent final filter. Test local triples by enumerating both relative shifts.
// Work in original numerator order and choose successive inverse classes.
const results=[];
function lift(a,q){for(let j=1;j<q;j++)if(a*j%q===1)return j;throw Error('not a unit')}
for(let [q,A] of found.values()){
 const T=A.filter(a=>gcd(a,q)===1);
 function distance(j,b){let z=j*lift(b,q)%q;return z*2>q?z-q:z}
 function row(j){
   let total=0n;
   for(let b of T)if(j!==b){
     const r=BigInt(Math.abs(distance(j,b))),Q=BigInt(q);
     let den=r*(3n*Q*Q-5n*r*r);
     total+=(300000n*Q*Q+den-1n)/den;
   }
   assert.ok(16n*total<1700000n);
 }
 function ok(j,b,r){
   const n=distance(j,b);
   // angle = pi/q times (2*j*r + n-1 + q*[n<0]), target pi.
   const d=((2*j*r+n-1+(n<0?q:0))%(2*q)+2*q)%(2*q);
   assert.ok(Math.abs(n)===2||Math.abs(n)===4);
   return (Math.abs(n)===2?6:4)*Math.abs(q-d)<q;
 }
 for(let j of T)row(j);
 let forbidden=null;
 for(let a of T){
   const b=T.find(x=>Math.abs(distance(a,x))===2);
   const c=T.find(x=>Math.abs(distance(b,x))===2);
   assert.ok(a!==b&&b!==c&&a!==c);
   let possible=false;
   for(let r=0;r<q&&!possible;r++)if(ok(a,b,r))
     for(let s=0;s<q;s++)if(ok(b,c,s-r)&&ok(a,c,s)){possible=true;break}
   if(!possible){forbidden=[a,b,c];break}
 }
 if(forbidden){results.push({q,A,forbidden});continue}
 assert.equal(q,511);assert.deepEqual(A,[1,2,4,8,16,32,64,128,256]);
 let free=new Uint8Array(q).fill(1),shifts=[];
 for(let a of A.slice().reverse()){
   let choices=[];
   for(let r=0;r<(a===256?1:q);r++){
     let C=[];for(let i=0;i<q;i++)if((a*(q+r-i))%q<a)C.push(i);
     assert.equal(C.length,a);if(C.every(x=>free[x]))choices.push([r,C]);
   }
   assert.equal(choices.length,1);let [r,C]=choices[0];shifts.push(r);
   for(let x of C)free[x]=0;
 }
 assert.ok(free.every(x=>x===0));assert.deepEqual(shifts,initial.shifts);
 results.push({q,A,shifts});
}
assert.equal(results.filter(x=>x.shifts).length,1);
console.log(JSON.stringify({stats,results},null,2));
