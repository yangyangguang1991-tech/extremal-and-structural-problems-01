'use strict';
// Independent consistency checks for 161B and the averaged rows of 161D.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
function gcd(x,y){return y===0?x:gcd(y,x%y)}
function factors(n){
  let out=[];
  for(let p=2;p*p<=n;p+=p===2?1:2){
    if(n%p)continue;
    let u=1;do{u*=p;n/=p}while(n%p===0);
    out.push([p,u]);
  }
  if(n>1)out.push([n,n]);
  return out;
}
function phi(n){for(const [p] of factors(n))n-=n/p;return n}
function carm(n){
 let a=1;
 for(let [p,u] of factors(n)){
   const b=p===2&&u>=8?u/4:phi(u);a*=b/gcd(a,b);
 }
 return a;
}
function pow(a,n,m){return n===0?1:(n%2?a*pow(a,n-1,m)%m:pow(a*a%m,n/2,m))}
function checkOrder(root,order,p){
 const x=BigInt(root),l=BigInt(p);
 function pwr(n){let a=x,r=1n;while(n){if(n%2)r=r*a%l;a=a*a%l;n=Math.floor(n/2)}return r}
 assert.equal(pwr(order),1n);
 for(const [d] of factors(order))assert.notEqual(pwr(order/d),1n);
}
const table=fs.readFileSync(path.join(__dirname,'161B.csv'),'utf8').trim().split(/\r?\n/).slice(1);
assert.equal(table.length,8190);
let modular=0,total=0,columns=0,blocks=0;
for(const [i,line] of table.entries()){
 const vals=line.split(',').map(Number);assert.equal(vals.length,11);
 const [q,lambda,g,N,b,h,l,z,rank,rows,attempts]=vals;
 assert.equal(q,3+i);assert.equal(lambda,carm(q));assert.equal(g,gcd(q,lambda));
 assert.equal(N,phi(q)/2);assert.equal(b,Math.max(1,phi(g)/2));assert.equal(h*b,N);
 assert.equal(rank,N);total+=N;
 if(b===1){assert.deepEqual([l,z,rows,attempts],[0,0,0,0]);continue}
 assert.equal(phi(l),l-1);assert.equal(attempts,1);assert.ok(b<=rows&&rows<=phi(lambda));
 checkOrder(z,q/g*lambda,l);modular++;columns+=rank;blocks+=h;
}
let nrows=0,exponents=0,matrices=0,pairs=0,changed=0,example=null;
for(let q=3;q<=140;q++){
 let M=phi(q),m=q/gcd(q,M)*M,F=phi(m)/M;
 let counts=new Int32Array(q),seen=new Map(),U=[];
 for(let s=1;s<m;s++){
   if(gcd(m,s)!==1)continue;
   const x=pow(s%q,(M-s%M)%M,q);counts[x]++;U.push([s,x]);
   if(seen.has(s%q)&&seen.get(s%q)[1]!==x){
     changed++;if(!example)example={q,m,first:seen.get(s%q),second:[s,x]};
   }
   seen.set(s%q,[s,x]);
 }
 exponents+=U.length;
 for(let x=1;x<q;x++)assert.equal(counts[x],gcd(x,q)===1?F:0);
 nrows+=M;
 const labels=[];
 for(let n=1;n<q/2&&labels.length<6;n++)if(gcd(q,n)===1)labels.push(n);
 const col=labels.map(()=>new Int32Array(q));
 for(const [s,x] of U){
    const dest=labels.map(n=>x*pow(n,s,q)%q);
    assert.equal(dest[0],x);assert.equal(new Set(dest).size,labels.length);
    dest.forEach((y,j)=>col[j][y]++);pairs+=dest.length*(dest.length-1)/2;
 }
 for(const C of col)assert.deepEqual(C,counts);
 matrices+=labels.length;
}
console.log(JSON.stringify({table:table.length,modular,total,columns,blocks,nrows,exponents,matrices,pairs,changed,example}));