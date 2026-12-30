'use strict';
const check=require('node:assert/strict');
const residue=(x,q)=>((x%q)+q)%q;
const gcd=(x,y)=>y?gcd(y,x%y):x;
function prime(p){if(p<2)return false;for(let j=2;j*j<=p;j++)if(p%j===0)return false;return true}
function power(x,a,p){let r=1;x=residue(x,p);while(a){if(a%2)r=r*x%p;x=x*x%p;a=Math.floor(a/2)}return r}
function field(q){
 let p=Math.ceil(2e6/q)*q+1;
 while(!prime(p))p+=q;
 check.ok(p*p<Number.MAX_SAFE_INTEGER);
 const units=[];for(let j=1;j<q;j++)if(gcd(j,q)===1)units.push(j);
 for(let u=2;u<p;u++){
  const z=power(u,(p-1)/q,p),Z=[1];
  for(let i=1;i<=q;i++)Z[i]=Z[i-1]*z%p;
  if(Z.indexOf(1,1)!==q)continue;
  let inverse=Z.map((a,i)=>i%q?power(1-a,p-2,p):0);
  for(let i=1;i<q;i++)check.equal(residue((1-Z[i])*inverse[i],p),1);
  const val=(b,v,h)=>Z[residue(h*v,q)]*inverse[residue(h*b,q)]%p;
  const tests=(B,V)=>units.every(h=>{
    let t=0;for(let j=0;j<B.length;j++)t+=val(B[j],V[j],h);
    check.ok(Number.isSafeInteger(t));return t%p===0;
  });
  return {p,z,val,tests};
 }
 throw Error("no root");
}
const predicted=(k,q,sgn)=>{
 if(sgn===1)return [];
 return [-1,0,1].map(s=>Array.from({length:k},(_,j)=>residue((2**j-1)*((q+1)/2)+s*((1-(-2)**j)/3),q))).map(V=>V.join(',')).sort();
};
function exactTiny(k){
 const sign=k%2?1:-1,q=(2**k+sign)/3,{p,z,val,tests}=field(q);
 const options=2*q,half=Math.floor((k-1)/2),table=new Map();
 const U=(i,x)=>(x<q?1:-1)*2**i;
 const values=Array.from({length:k},(_,i)=>Array.from({length:options},(_,x)=>val(U(i,x),x%q,1)));
 let numLeft=0,numRight=0,collisions=0,solutions=[];
 function left(j,r,code){
   if(j>half){let a=table.get(r);if(!a)table.set(r,a=[]);a.push(code);numLeft++;return}
   for(let x=0;x<options;x++)left(j+1,(r+values[j][x])%p,code*options+x);
 }
 function right(j,r,code){
   if(j===k){
     numRight++;const candidates=table.get((p-r)%p);if(!candidates)return;
     for(let l of candidates){
       collisions++;
       const A=[0];for(let t=half-1;t>=0;t--)A.push(Math.floor(l/options**t)%options);
       for(let t=k-half-2;t>=0;t--)A.push(Math.floor(code/options**t)%options);
       const B=A.map((x,i)=>U(i,x)),V=A.map(x=>x%q);
       if(tests(B,V)){check.ok(B.every(v=>v>0));solutions.push(V.join(','))}
     }
     return;
   }
   for(let x=0;x<options;x++)right(j+1,(r+values[j][x])%p,code*options+x);
 }
 left(1,values[0][0],0);right(half+1,0,0);
 check.equal(numLeft*numRight,options**(k-1));check.deepEqual(solutions.sort(),predicted(k,q,sign));
 return {k,q,p,z,numLeft,numRight,pairs:numLeft*numRight,collisions,solutions};
}
// A pair of directed enclosures for pi via Machin's formula.
const S=10n**24n;
function atan(a){
 let l=0n,h=0n;
 for(let i=0;i<=20;i++){
   const z=S/((2n*BigInt(i)+1n)*a**BigInt(2*i+1));
   if(i===20)h+=z+1n;else if(i%2){l-=z+1n;h-=z}else{l+=z;h+=z+1n}
 }
 return [l,h];
}
const [a,b]=atan(5n),[c,d]=atan(239n),PI=16n*a-4n*d,PI2=16n*b-4n*c;
check.ok(PI>31415926535897932384n*100000n&&PI2<31415926535897932385n*100000n);
const up=(a,b)=>(a+b-1n)/b;
function sine(num,den){
 check.ok(num>=0n&&2n*num<=den);
 if(!num)return [0n,0n];
 const l=PI*num/den,h=up(PI2*num,den),l2=l*l,h2=h*h;
 let lo=l,hi=h,lt=l,ht=h;
 // 15 is the last odd index, 16 the last even index.
 for(let i=1;i<=16;i++){
   const den=S*S*BigInt(2*i*(2*i+1));lt=lt*l2/den;ht=up(ht*h2,den);
   if(i%2){lo-=ht;hi-=lt}else{if(i<16)lo+=lt;hi+=ht}
 }
 // evaluating sin at the exact argument via term intervals needs no
 // monotonicity assumption at the rounded endpoints.
 return [lo,hi];
}
function diffs(k,F,bits){
 const q=(2**k-1)/3,m=2**bits,{p,z,tests}=field(q);
 let words=0,closed=0,solutions=[];
 const d=[],B=Array.from({length:k},(_,i)=>2**i);
 function extend(first,here,j){
   if(j===k){
     check.equal(first,here);words++;
     const V=[0];let delta=0;
     for(let i=0;i<k;i++){
        delta+=d[i]*2**i;
        if(i<k-1)V.push(residue(delta+(2**(i+1)-1)*(q+1)/2,q));
     }
     if(delta%q!==0)return;closed++;
     if(tests(B,V))solutions.push(V.join(','));
     return;
   }
   for(const next of [-1,1]){
     if(j===k-1&&next!==first)continue;
     for(let x=-F;x<=F;x+=2){
       if((3*x-here+2*next)%m!==0)continue;
       d.push(x);extend(first,next,j+1);d.pop();
     }
   }
 }
 for(const first of [-1,1])extend(first,first,0);
 check.deepEqual(solutions.sort(),[-1,1].map(s=>Array.from({length:k},(_,j)=>residue((2**j-1)*((q+1)/2)+s*((1-(-2)**j)/3),q)).join(',')).sort());
 return {p,z,words,closed,solutions};
}

function energy(k){
 const q=(2n**BigInt(k)-1n)/3n;
 const A=[null];
 for(let l=1;l<k;l++){
   const f=2n**BigInt(k-l),u=f>q?f-q:f;
   check.ok(u>0n&&u<q);
   const ab=sine(2n*u>q?q-u:u,q);
   check.ok(ab[0]>0n);A.push(ab);
 }
 const right=up(2n*S*S,A[1][0]);
 function lower(l,d,j=1n){
    const T=2n**BigInt(l),n=j*q-T*d;
    if(n<=0n)return 0n;
    const t=sine(n,T*q)[0];return 2n*t*t/A[l][1];
 }
 let cap=0n,scanned=0,viable=[];
 for(let d=1n;d<=BigInt(80*k)&&10n*d<q;d+=2n){
    scanned++;
    const t=sine(d,q)[0];let value=2n*t*t/A[k-1][1];
    for(let l=2;l<k-1&&value<=right;l++)value+=lower(l,d);
    if(value<=right){cap=d;viable.push(Number(d))}
 }
 check.ok(cap>0n);
 let base=0n,bits=0;for(let l=2;l<k;l++)base+=lower(l,cap);
 for(let l=3;l<k;l++)if(base+lower(l,cap,3n)-lower(l,cap)>right)bits=l;
 check.ok(bits>=3);
 let enumerated=null;
 if(3n*cap+3n>=2n**BigInt(bits)){check.ok(k===8||k===10);enumerated=diffs(k,Number(cap),bits)}
 return {k,q:Number(q),scanned,viable,cap:Number(cap),bits,enumerated};
}
const tiny=[5,6,7].map(exactTiny),bound=[];
for(let k=8;k<40;k+=2)bound.push(energy(k));
console.log(JSON.stringify({tiny,bound},null,2));
