'use strict';
const assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const D=[2n,3n,4n,6n,8n,9n,12n];
const units=D.map(x=>72n/x);
assert.equal(units.reduce((a,b)=>a+b),113n);
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){
 let x=a,y=q,r=1n,s=0n;
 while(y){const k=x/y;[x,y]=[y,x%y];[r,s]=[s,r-k*s];}
 assert.equal(x,1n);return (r%q+q)%q;
}
function make(m,copies){
 const primes=[];
 for(let p=5;p<=m+1;p+=2)if(m%(p-1)===0){
   let i=2;while(i*i<=p&&p%i)i++;
   if(i*i>p)primes.push(p);
 }
 const q=primes.reduce((a,p)=>a*BigInt(p),1n);
 const norm=x=>{x%=q;return 2n*x<q?x:q-x};
 const forbidden=[...new Set(D.flatMap(x=>D.map(y=>norm(x*inv(y,q)))))];
 assert.ok(forbidden.length<=49);
 const U=new Set(),rings=[],bases=[];
 let b=0,h=0;
 for(let root=1n;bases.length<copies;root++){
    if(gcd(root,q)!==1n||U.has(norm(root)))continue;
    bases.push(String(root));let z=norm(root),start=U.size;
    while(!U.has(z)){
       const layer=[];let x=z;
       do{
          assert.ok(!U.has(x));U.add(x);layer.push(x);
          x=norm(2n*x);
       }while(x!==z);
       if(!b)b=layer.length;
       assert.equal(layer.length,b);rings.push(layer);
       z=norm(3n*z);
    }
    if(!h)h=U.size-start;
    assert.equal(U.size-start,h);assert.ok(h<=m*m&&m%b===0);
 }
 assert.ok(b>49);
 const holes=new Set(),blocked=new Set();
 function drop(x){
    assert.ok(U.has(x)&&!blocked.has(x));
    holes.add(x);for(let z of forbidden)blocked.add(norm(x*z));
 }
 for(const layer of rings)drop(layer.find(x=>!blocked.has(x)));
 const mandatory=holes.size;
 const extra=Math.min(Math.floor(U.size/250),Math.floor((h-h/b)/2));
 const target=U.size-mandatory-extra;
 assert.equal(Math.ceil(target/(h-h/b)),copies);
 for(const x of U){
   if(U.size-holes.size===target)break;
   if(!blocked.has(x))drop(x);
 }
 const X=new Set([...U].filter(x=>!holes.has(x)));
 assert.equal(X.size,target);
 // Check the resulting set directly, ignoring the deletion log.
 const incoming=new Set();
 let min=114,missing=0;
 const hash=createHash('sha256');
 for(const x of X){
   hash.update(x.toString()+'\n');
   assert.equal(gcd(x,q),1n);
   const next=norm(x*2n);if(X.has(next))incoming.add(next);
   const T=new Set();let sum=0;
   for(let i=0;i<D.length;i++){
      const y=norm(D[i]*x);
      assert.ok(y!==x&&U.has(y)&&!T.has(y));T.add(y);
      if(X.has(y))sum+=Number(units[i]);else missing++;
   }
   assert.ok(sum>=77);min=Math.min(min,sum);
 }
 // Doubling is injective. A cycle would leave vertices not reached from a start.
 let reached=0,paths=0,longest=0;
 for(const x of X)if(!incoming.has(x)){
   let y=x,len=0;paths++;
   while(X.has(y)){y=norm(2n*y);len++;assert.ok(len<=b);}
   longest=Math.max(longest,len);reached+=len;
 }
 assert.equal(reached,X.size);assert.ok(longest<b);
 return {m,primes,q:String(q),dyadicOrder:b,subgroup:h,bases,cosets:copies,orbits:rings.length,extra,points:X.size,paths,longest,missing,minNumerator:min,denominator:72,sha256:hash.digest('hex')};
}
const rows=[[60,3],[120,2],[180,1],[240,1],[360,1],[420,1],[840,1]].map(z=>make(...z));
console.log(JSON.stringify({rows,pointChecks:rows.reduce((s,x)=>s+x.points,0)},null,2));
