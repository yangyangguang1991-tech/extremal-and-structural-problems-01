'use strict';
// Rational checks for the height estimates and the subsequent comparison of walks.
const assert=require('node:assert/strict');
const gcd=(a,b)=>b?gcd(b,a%b):a;
function Q(a,b=1n){
   a=BigInt(a);b=BigInt(b);assert(b>0n);
   const g=gcd(a<0n?-a:a,b);
   return {a:a/g,b:b/g};
}
const add=(x,y)=>Q(x.a*y.b+x.b*y.a,x.b*y.b);
const sub=(x,y)=>add(x,Q(-y.a,y.b));
const mul=(x,y)=>Q(x.a*y.a,x.b*y.b);
const div=(x,y)=>mul(x,Q(y.b,y.a));
const power=(x,k)=>Q(x.a**BigInt(k),x.b**BigInt(k));
const lt=(x,y)=>x.a*y.b<x.b*y.a;
const report=x=>{assert(x.a>=0n);let z=String((x.a*1000000000n+x.b-1n)/x.b).padStart(10,'0');return z.slice(0,-9)+'.'+z.slice(-9)};
const primes=[];for(let p=2;p<=1600;p++)if(primes.every(r=>p%r))primes.push(p);
function E(m){return primes.filter(p=>p<=m).reduce((x,p)=>mul(x,Q(p,p-1)),Q(1))}
assert(primes.filter(z=>z>=29).length<=250);assert(lt(E(1600),Q(66,5)));
const F=Q(141,10),limit=Q(999,1000),records=[];
function cost(D,p,f=F,fixed=false){
  const l=Q(p,1000);
  return add(l,div(mul(Q(2),add(f,div(Q(5),l))),fixed?Q(D):sub(Q(D),div(Q(2),l))))
}
function check(id,D,p,ordinary,f=F,fixed=false){
   const total=add(ordinary,cost(D,p,f,fixed));
   assert(lt(total,limit),id);
   records.push({id,D,p,upper:report(total)})
}
check('P1600-small',3200,56,Q(66*100,5*1600),Q(18));
check('P1600-other',101,315,Q(0),Q(18),true);
assert(lt(mul(Q(66,5),Q(1700,1600)),F));
for(const [r,D,p] of [[17,2048,70],[19,1024,100],[29,300,180]])
  check('v'+r,D,p,div(F,Q(r)));
const layers=[];
let C=100n+2048n+2n*1024n+250n*300n;
for(const [a,b,D,p,k] of [[7,13,2600,62,4],[5,7,560,135,3],[3,5,1000,100,5]]){
   const sum=primes.filter(s=>a<s&&s<=b).reduce((x,s)=>add(x,Q(1,s)),Q(0));
   const inc=sub(E(b),E(a));
   check('strip'+b,D,p,add(inc,mul(F,power(sum,k))));
   C+=BigInt(D)*(BigInt(k-1)*(C-1n)+1n);
   layers.push({a,b,k,increment:report(inc),height:String(C)})
}
assert(C<2n**52n);
check('ordinary step',2048,70,Q(3,4));
const K=2048n,W=K,J=2n*W+4n,L=3n*J+2n,N=2n**16n;
const V=2n**100n,U=V*V;
assert(2n*L+6n+7n+1600n*201n<V);
assert(4n*(3n+9n+27n+81n+243n)<K);
assert(3n**W*K<4n*2n**J);
assert(2n**(L-1n)>6n**J);
assert(C+2n*K*(8n*C+1n)<=17n*K*C);
assert((2n*K+1n)*17n*K*C+2n*K<2n**80n);
assert((2n*K+1n)*U+2n*K*V<2n**13n*U);
assert(8n*2n**13n<=N);
assert(2n*N*2n**80n*V<=U/8n);
console.log(JSON.stringify({primeCount:primes.length,E1600:report(E(1600)),records,layers,K:Number(K),W:Number(W),J:Number(J),L:Number(L),N:Number(N),exponent:200},null,2));
