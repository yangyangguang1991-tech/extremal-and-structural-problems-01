"use strict";
// 157Q. Cubical sign certificate in Bernstein form, degree (2,2,2).
const check=(z,m)=>{if(!z)throw Error(m);};
const add=(...args)=>Array.from({length:Math.max(...args.map(a=>a.length))},(_,j)=>args.reduce((s,a)=>s+(a[j]||0n),0n));
function mul(...args){return args.reduce((a,b)=>{
  const c=Array(a.length+b.length-1).fill(0n);
  for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];
  return c;
});}
function choose(n,k){
  if(k>n||k<0)return 0n;
  let c=1n;for(let j=1;j<=k;j++)c=c*BigInt(n+1-j)/BigInt(j);
  return c;
}
// At r=5i/4, h=j, lambda=k/2.  A=4/C, U=4u/C, X2=8x/C.
function polynomials(i,j,k){
  const U=4n*j,A=5n*i*j,X2=2n*U+A;
  const P4=[4n*U*U-A*A,-8n*U*A,5n*A*A],N=[-X2,2n*A,2n*U,-4n*A];
  const H=[2n,0n,-k],G=[8n,-A*k],M=[0n,0n,1n,0n,-1n];
  // H=2(1-lambda t^2), G=8(1-lambda t/C).
  // Multiply D(1-lambda t^2)^2/C^2 by 256.
  const f=add(mul(P4,H,H),mul([4n],N,G,H),
    mul(M,add(mul([-4n*A*A*k],H),mul([0n,8n*k*A],G),mul([-4n],G,G))));
  const d=Array.from({length:7},(_,m)=>f.reduce((s,z,b)=>s+z*choose(6-b,m-b),0n));
  const tail=8n*(2n-k)*(U-A)**2n+24n*A*(A*k-8n);
  check(2n*d[6]===(2n-k)*tail,'last coefficient');
  return [d[2],d[3],d[4],d[5],tail,16n*(2n-k)*(2n-k*j)-k*k*A];
}
// Table indexed by 9*i+3*j+k. Convert values to coefficients,
// or split a coefficient array at the midpoint. Scale by 2 or 4.
function op(table,stride,side){
  const out=new Array(27);
  for(let i=0;i<27;i++)if(Math.floor(i/stride)%3===0){
    const a=table[i],b=table[i+stride],c=table[i+2*stride];
    const d=a+2n*b+c;
    const abc=side===0?[2n*a,4n*b-a-c,2n*c]:
         side<0?[4n*a,2n*(a+b),d]:[d,2n*(b+c),4n*c];
    for(let r=0;r<3;r++)out[i+r*stride]=abc[r];
  }
  return out;
}
const values=Array.from({length:27},(_,n)=>polynomials(BigInt(Math.floor(n/9)),BigInt(Math.floor(n/3)%3),BigInt(n%3)));
const coefficients=values[0].map((_,i)=>[9,3,1].reduce((v,s)=>op(v,s,0),values.map(t=>t[i])));
const nonpos=a=>a.every(b=>b<=0n),pos=a=>a.every(b=>b>0n);
let nodes=0,leaves=0,maxDepth=0;
function prove(t,dep,where){
  nodes++;maxDepth=Math.max(dep,maxDepth);
  if(t[5].every(b=>b<0n)||[0,1,2,3].every(i=>nonpos(t[i])||pos(t[i+1]))){leaves++;return;}
  if(dep>=60)throw Error('unknown '+where+' '+t.map(a=>[Number(a[0])*4**(-dep),Number(a[26])*4**(-dep)]));
  for(let side of [-1,1])prove(t.map(a=>op(a,[9,3,1][dep%3],side)),dep+1,where+(side>0?'1':'0'));
}
prove(coefficients,0,'');
console.log("157Q PASS", {nodes,leaves,maxDepth});
