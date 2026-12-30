'use strict';
// Integer checks of exponentiated bounds (4)-(7), including the S-part of q.
const assert=require('node:assert/strict');
const abs=x=>x<0n?-x:x;
function gcd(x,y){while(y)[x,y]=[y,x%y];return x}
function powPart(x,p){
  assert.ok(x>0n);let t=1n;
  while(x%p===0n){x/=p;t*=p}
  return t;
}
function inner(x,S){return S.reduce((s,p)=>s*powPart(x,p),1n)}
function out(x,S){return x/inner(x,S)}
const product=xs=>xs.reduce((a,b)=>a*b,1n);
const primes=[2n,3n,5n,7n,11n,13n,17n,19n];
let all=0,inside=0,outside=0,mixed=0,monomialCollisions=0;
const orders=[2,3,4];
for(let q=7n;q<=100n;q++)for(let [a,b] of [[2n,3n],[5n,7n],[11n,13n],[17n,29n]]){
  if(gcd(q,a*b)!==1n)continue;
  const u=q+a,v=q+b,H=u*v;
  for(let degree of orders){
    const d=BigInt(degree),D=(a*b)**d,Z=[];
    for(let i=0n;i<=d;i++)for(let j=0n;j<=d;j++)Z.push(u**i*a**(d-i)*v**j*b**(d-j));
    if(new Set(Z).size<Z.length){monomialCollisions++;continue}
    assert.equal(Z[0],D);
    const Y=Z.slice(1).map(x=>x-D),m=BigInt(Y.length);
    const max=Y.reduce((x,y)=>x<y?y:x),G=Y.reduce(gcd),height=max/G;
    assert.ok(height<=2n*H**d);assert.equal(G%q,0n);
    const inf=product(Y); // positive u/a,v/b > 1, so the smallest archimedean monomial is 1.
    for(let n of [1,3,5,8]){
       const S=primes.slice(0,n),E=out(a*b*u*v,S),qs=inner(q,S),qo=q/qs;
       if(qs===1n)outside++;else if(qo===1n)inside++;else mixed++;
       const den=out(D,S),normDen=inner(G,S)*den;
       assert.ok(max*(E**d)>=height*qo*normDen);
       let J=1n;
       for(let p of S){
          let k=0,largest=0n;
          for(let i=0;i<Z.length;i++){
             const val=powPart(Z[i],p);
             if(val>largest){largest=val;k=i}
          }
          for(let i=0;i<Z.length;i++)if(i!==k)J*=powPart(abs(Z[i]-Z[k]),p);
       }
       const formDen=J*den**m;
       assert.ok(inf*qs**m<=formDen*(2n**m)*E**((m+1n)*d)*H**d);
       assert.ok(max**m*formDen*H**d*E**((2n*m+1n)*d)*2n**m >=
                 normDen**m*inf*height**m*q**m);
       all++;
    }
  }
}
assert.equal(all,inside+outside+mixed);assert.ok(mixed>0&&inside>0&&outside>0);
console.log(JSON.stringify({moduli:[7,100],degrees:orders,all,inside,outside,mixed,monomialCollisions},null,2));
