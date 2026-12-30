"use strict";
// Run with node 154D-verify.cjs. No external dependencies.
// Integer vector arithmetic uses small exact integers, moment identities use BigInt.
function check(ok,what){if(!ok)throw Error(what);}
function pop(x){let c=0;for(;x;x&=x-1)c++;return c;}
function dot(x,y){let s=0;for(let i=0;i<x.length;i++)s+=x[i]*y[i];return s;}
function prod(x,y){const c=Array(x.length+y.length-1).fill(0n);
 for(let i=0;i<x.length;i++)for(let j=0;j<y.length;j++)c[i+j]+=x[i]*y[j];
 return c;
}
function sphereMoment(d,j){
 if(j%2)return [0n,1n];
 let num=1n,den=1n;
 for(let i=0;i<j;i+=2){num*=BigInt(1+i);den*=BigInt(d+i);}
 return [num,den];
}
function kernel(d,N,m,factor) {
 let q=prod(factor,factor);if(m%2)q=prod(q,[1n,1n]);
 check(q.length===m+1,"kernel degree");
 let x=0n,y=1n;
 for(let j=0;j<=m;j++) {
   const [u,v]=sphereMoment(d,j);x=x*v+q[j]*u*y;y*=v;
 }
 const total=q.reduce((s,t)=>s+t,0n);
 check(total>0n&&BigInt(N)*x===total*y,"kernel normalization");
}
function certify(label,points,norm,d,N,m,factor){
 check(points.length===N,label+" count "+points.length);
 kernel(d,N,m,factor);
 const pairs=new Map();
 for(let i=0;i<N;i++){
   check(dot(points[i],points[i])===norm,"squared norm");
   for(let j=0;j<i;j++){
     const t=dot(points[i],points[j]);
     check(Math.abs(t)<=norm&&t!==norm,"distinct");
     pairs.set(t,(pairs.get(t)??0)+2);
   }
 }
 pairs.set(norm,N);
 for(let k=1;k<=m;k++){
   const [a,b]=sphereMoment(d,k);
   let sum=0n; for(const [t,c] of pairs)sum+=BigInt(c)*BigInt(t)**BigInt(k);
   check(sum*b===BigInt(N)**2n*BigInt(norm)**BigInt(k)*a,label+" moment "+k);
 }
 console.log(label,"N",N,"order",m,"pairs",N*(N-1)/2,"inner products times",norm,[...pairs.keys()].sort((x,y)=>x-y));
}
function section(points,normal,ip,h) {
 check(dot(normal,normal)===ip*h,"projection");
 const out=points.filter(x=>dot(x,normal)===ip).map(x=>x.map((v,i)=>h*v-normal[i]));
 check(out.every(y=>dot(y,normal)===0),"orthogonality");
 return out;
}
function typeA(d,amp) {
 let points=[];
 for(let i=0;i<d;i++)for(let j=0;j<i;j++)for(let a of [-amp,amp])for(let b of [-amp,amp]){
  const v=Array(d).fill(0);v[i]=a;v[j]=b;points.push(v);
 }
 return points;
}
// Icosahedron. Pair (a,b) denotes a+b*tau, tau^2=tau+1.
function goldenDot(x,y){
 let a=0,b=0;
 for(let j=0;j<3;j++){
  let [u,v]=x[j],[r,s]=y[j];a+=u*r+v*s;b+=u*s+v*r+v*s;
 }
 return [a,b];
}
const ico=[];
for(let k=0;k<3;k++)for(let i of [-1,1])for(let j of [-1,1]){
 let a=[[0,0],[i,0],[0,j]];ico.push(a.slice(k).concat(a.slice(0,k)));
}
for(let x of ico) {
 let hist=[0,0,0,0];
 for(let y of ico) {
   let [a,b]=goldenDot(x,y);
   if(a===2&&b===1)hist[0]++;else if(a===-2&&b===-1)hist[1]++;
   else if(a===0&&b===1)hist[2]++;else if(a===0&&b===-1)hist[3]++;
   else throw Error("golden inner product");
 }
 check(hist.join()==="1,1,5,5","golden multiplicities");
}
kernel(3,12,5,[-1n,0n,5n]);
for(let i=0;i<=2;i++){
 const [a,b]=sphereMoment(3,2*i);
 check((2n*5n**BigInt(i)+10n)*b===12n*a*5n**BigInt(i),"icosahedron even moments");
}
console.log("icosahedron N 12 order 5");
const E8=typeA(8,2);
for(let i=0;i<256;i++)if(!(pop(i)%2))E8.push(Array.from({length:8},(_,k)=>1-2*((i>>k)&1)));
certify("E8",E8,8,8,240,7,[0n,-1n,0n,4n]);
const S56=section(E8,E8[0],4,2);
certify("section56",S56,24,7,56,5,[-1n,0n,9n]);
const S27=section(S56,S56[0],8,3);
certify("section27",S27,192,6,27,4,[-1n,2n,8n]);
// Golay code.
const C=[],O=[];
let gen=0;for(let j of [0,1,5,6,7,9,11])gen|=1<<j;
for(let i=0;i<4096;i++){
 let b=0;for(let j=0;j<12;j++)if((i>>j)&1)b^=gen<<j;
 b|=(pop(b)%2)<<23;
 check([0,8,12,16,24].includes(pop(b)),"code weight");
 C.push(b);if(pop(b)===8)O.push(b);
}
check(new Set(C).size===4096&&O.length===759,"code size");
for(let i=0;i<12;i++)for(let j=0;j<12;j++)check(pop(C[1<<i]&C[1<<j])%2===0,"code orthogonality");
// For each octad, count every five-subset. All disjoint keys, correct total.
const seen=new Set();
for(let o of O)for(let w=o;w;w=(w-1)&o)if(pop(w)===5){
 check(!seen.has(w),"repeated 5-subset");seen.add(w);
}
check(seen.size===42504,"Steiner 5-design");
function choose(n,k) {
 if(k<0||k>n)return 0n;
 let t=1n;for(let j=1;j<=k;j++)t=t*BigInt(n+1-j)/BigInt(j);
 return t;
}
let tests=0;
function checkEven(part) {
 const k=part.reduce((u,v)=>u+v,0),l=part.length,bk=BigInt(k);
 const A=4n*choose(24-l,2-l)*4n**(2n*bk);
 const top=choose(24-l,5-l),bot=choose(8-l,5-l);check(top%bot===0n,"block count");
 const B=128n*2n**(2n*bk)*(top/bot);
 const D=4096n*(BigInt(24-l)+part.reduce((t,j)=>t+9n**BigInt(j),0n));
 let u=1n,v=1n;
 for(let j of part)for(let i=0;i<j;i++)u*=BigInt(2*i+1);
 for(let i=0;i<k;i++)v*=BigInt(24+2*i);
 check((A+B+D)*v===196560n*32n**bk*u,"even monomial "+part);
 tests++;
}
function partitions(n,lim,prefix){
 if(n===0){checkEven(prefix);return;}
 for(let i=1;i<=Math.min(n,lim);i++)partitions(n-i,i,prefix.concat(i));
}
for(let k=0;k<=5;k++)partitions(k,k,[]);
for(let tag of [0,1,2]){
 const B=128n*256n*[1n,4n,0n][tag];
 const D=4096n*(-8n+[0n,-24n,8n][tag]);
 check(B+D===0n,"odd octad");
}
kernel(24,196560,11,[0n,1n,0n,-20n,0n,64n]);
// Only store sections while generating the 196560 vectors.
const x=Array(24).fill(0);x[0]=x[1]=4;
const y=Array(24).fill(1);y[0]=5;
check(dot(x,x)===32&&dot(y,y)===48,"section norms");
const S4600=[],S552=[];let count=0;
function accept(v) {
 check(dot(v,v)===32,"Leech norm");
 count++;
 if(dot(v,x)===16)S4600.push(v.map((a,i)=>2*a-x[i]));
 if(dot(v,y)===24)S552.push(v.map((a,i)=>2*a-y[i]));
}
for(let v of typeA(24,4))accept(v);
for(let o of O) {
 const ind=[];for(let j=0;j<24;j++)if((o>>j)&1)ind.push(j);
 for(let k=0;k<256;k++)if(pop(k)%2===0) {
  let v=Array(24).fill(0);for(let j=0;j<8;j++)v[ind[j]]=2-4*((k>>j)&1);accept(v);
 }
}
for(let word of C) {
 const v=Array.from({length:24},(_,j)=>1-2*((word>>j)&1));
 for(let j=0;j<24;j++){v[j]*=-3;accept(v);v[j]/=-3;}
}
check(count===196560,"Leech count");
console.log("Leech N",count,"order 11, even partitions",tests,"odd support cases",3);
check(S4600.every(v=>dot(v,x)===0)&&S552.every(v=>dot(v,y)===0),"section normals");
certify("section4600",S4600,96,23,4600,7,[0n,-1n,0n,9n]);
certify("section552",S552,80,23,552,5,[-1n,0n,25n]);
const S275=section(S552,S552[0],16,5);
certify("section275",S275,1920,22,275,4,[-1n,2n,24n]);
console.log("154D PASS 8 designs, 8 kernels");
