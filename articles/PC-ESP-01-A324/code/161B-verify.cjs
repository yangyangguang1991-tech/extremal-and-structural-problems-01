'use strict';
// Exact conjugate minors for the odd characters at s=1. Node.js, no packages.
// Run: node 161B-verify.cjs 8192 --csv > 161B.csv  (UTF-8 output).
const assert=require('node:assert/strict');

function gcd(a,b){while(b){let c=a%b;a=b;b=c}return a}
const lcm=(a,b)=>a/gcd(a,b)*b;
function power(a,b,p){let u=1;while(b>0){if(b%2)u=u*a%p;b=Math.floor(b/2);a=a*a%p}return u}
function prime(x){if(x<2)return false;for(let i=2;i*i<=x;i++)if(x%i==0)return false;return true}

function pp(x){
 const f=[];
 for(let i=2;i*i<=x;i++)if(x%i===0){
  let u=1;while(x%i===0){x/=i;u*=i}f.push([i,u]);
 }
 if(x>1)f.push([x,x]);
 return f;
}
function metadata(q){
 let n=1,lambda=1;
 for(let [p,u]of pp(q)){n*=u-u/p;lambda=lcm(lambda,p==2&&u>=8?u/4:u-u/p)}
 let g=gcd(q,lambda);
 return {n,lambda,g,m:q*(lambda/g)};
}
function size(g){return pp(g).reduce((s,[p,u])=>s*(u-u/p),1)}

function primitive(d,q){
 let ps=pp(d).map(x=>x[0]);for(let g=2;g<q;g++)if(power(g,d,q)==1&&ps.every(p=>power(g,d/p,q)!=1))return g;
 if(d==1)return 1;throw Error("primitive");
}
let ar=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function datum(q){
 let moduli=pp(q),gen=[];
 for(let [p,u]of moduli){
   let enc=x=>{let b=q/u,v=power(b,u-u/p-1,u);return ((x-1)*v%u*b+1)%q};
   if(p==2){if(u>2)gen.push([enc(u-1),2]);if(u>4)gen.push([enc(5),u/4])}
   else gen.push([enc(primitive(u-u/p,u)),u-u/p]);
 }
 let n=gen.reduce((u,v)=>u*v[1],1),lambda=gen.reduce((u,v)=>lcm(u,v[1]),1),g=gcd(q,lambda),m=lcm(q,lambda);
 let coord=ar(n,j=>gen.map(([t,o])=>{let k=j%o;j=(j-k)/o;return k}));
 let elem=coord.map(z=>z.reduce((u,r,i)=>u*power(gen[i][0],r,q)%q,1));
 let ind=new Int32Array(q).fill(-1);elem.forEach((x,j)=>ind[x]=j);
 let minus=ind[q-1];
 let pairing=(j,i)=>coord[j].reduce((s,v,t)=>s+v*coord[i][t]*(lambda/gen[t][1]),0)%lambda;
 let odd=ar(n,j=>j).filter(j=>pairing(j,minus)!=0);

 assert.equal(new Set(elem).size,n);
 assert.equal(odd.length,n/2);
 assert.equal(ind[1],0);
 assert.ok(elem.every(x=>gcd(q,x)===1));
 assert.ok(odd.every(j=>pairing(j,minus)===lambda/2));
 // The size of the kernel in each cyclic factor.
 let ker=gen.map(([x,o])=>{
  let t=1,a=x%g;
  while(a!==1%g){a=a*x%g;t++;assert.ok(t<=o)}
  assert.equal(o%t,0);return o/t;
 });
 assert.equal(ker.reduce((a,b)=>a*b,1)*size(g),n);
 let map=new Map();
 for(let j of odd){
   const key=coord[j].map((c,i)=>c%ker[i]).join(',');
   if(!map.has(key))map.set(key,[]);
   map.get(key).push(j);
 }
 const blocks=[...map.values()];
 assert.ok(blocks.every(a=>a.length===size(g)/2));
 function chpow(j,b){let k=0;for(let t=gen.length-1;t>=0;t--){let f=gen[t][1];k=k*f+coord[j][t]*b%f}return k}
 return {n,lambda,g,m,gen,elem,ind,odd,blocks,pairing,chpow};
}
function root(m,p){
 const factors=pp(m).map(x=>x[0]);
 assert.equal((p-1)%m,0);
 for(let x=2;x<p;++x){
  let z=power(x,(p-1)/m,p);
  if(factors.every(t=>power(z,m/t,p)!==1)){
    assert.equal(power(z,m,p),1);return z;
  }
 }
 throw Error('root');
}
function DFT(C,gen,lambda,H,p){
 // Each coordinate is a cyclic group. Coordinate 0 varies fastest.
 let stride=1;
 for(let [,o] of gen){
   let jump=stride*o,M=lambda/o;
   let B=new Float64Array(C.length);
   let root=ar(o,j=>H[j*M]);
   for(let j=0;j<o;++j){
    const v=ar(o,k=>root[(j*k)%o]);
    for(let start=0;start<C.length;start+=jump)
     for(let i=start;i<start+stride;++i){
      let s=0;
      for(let k=0;k<o;++k)s=(s+C[i+k*stride]*v[k])%p;
      B[i+j*stride]=s;
     }
   }
   C=B;stride=jump;
 }
 return C;
}
function test(q,data,p){
 const {n,lambda,m,gen,elem,ind,odd,blocks,pairing,chpow}=data;
 assert.ok(p<90000000 && p*p+p<Number.MAX_SAFE_INTEGER && prime(p));
 let z=root(m,p),t=power(z,m/q,p),h=power(z,m/lambda,p);
 let C=elem.map(x=>{
   let u=power(t,x,p);assert.notEqual(u,1);
   return (u+1)*power((u+p-1)%p,p-2,p)%p;
 });
 let H=ar(lambda,j=>power(h,j,p));
 let T=DFT(C,gen,lambda,H,p);
 // Cross-check a few entries by the untensored sum.
 for(let j of [odd[0],odd[Math.floor(odd.length/2)],odd[odd.length-1]]){
   let w=0;for(let i=0;i<n;i++)w=(w+C[i]*H[pairing(j,i)])%p;
   assert.equal(T[j],w);
 }
 let B=[];
 for(let b=1;b<lambda;b++)if(gcd(b,lambda)===1){
   let s=b;while(ind[s%q]<0){s+=lambda;assert.ok(s<m)}
   B.push([b,ind[s%q]]);
 }
 let rank=0,maxRow=0;
 for(let a of blocks){
   let L=a.length,rows=ar(L,()=>null),r=0,num=0;
   for(let [b,i]of B){
     ++num;
     let u=new Float64Array(L);
     for(let k=0;k<L;k++){
       let j=chpow(a[k],b);u[k]=T[j]*H[(lambda-pairing(j,i))%lambda]%p;
     }
     for(let j=0;j<L;j++)if(u[j]){
       if(!rows[j]){
         let t=power(u[j],p-2,p);
         for(let k=j;k<L;k++)u[k]=u[k]*t%p;
         assert.equal(u[j],1);rows[j]=u;++r;break;
       }
       let w=p-u[j];for(let k=j;k<L;k++)u[k]=(u[k]+w*rows[j][k])%p;
       assert.equal(u[j],0);
     }
     if(r===L)break;
   }
   rank+=r;maxRow=Math.max(maxRow,num);
 }
 return {p,z,rank,maxRow};
}
const hi=Number(process.argv[2]||8192);
assert.ok(Number.isSafeInteger(hi)&&hi>=3&&hi<=20000);
let count=0,proved=0,cols=0,examined=0,maxP=0,maxB=0,extra=0,numBlocks=0;
const csv=process.argv.includes('--csv');
if(csv)console.log('q,lambda,g,N,blocksize,blocks,prime,root,rank,maxrows,attempts');
for(let q=3;q<=hi;q++){
 let {n,lambda,g,m}=metadata(q),b=size(g);
 assert.equal(n,size(q));cols+=n/2;
 if(b<=2){
   proved++;
   if(csv)console.log([q,lambda,g,n/2,1,n/2,0,0,n/2,0,0].join(','));
   continue;
 }
 let data=datum(q);
 for(let x of ['n','lambda','g','m'])assert.equal(data[x],{n,lambda,g,m}[x]);
 let p=1,r,attempt=0;
 do{
   assert.ok(++attempt<=30,'no full-rank certificate for '+q);
   do{p+=m}while(!prime(p));
   r=test(q,data,p);
 }while(r.rank!==n/2);
 count++;examined+=r.rank;extra+=attempt-1;numBlocks+=data.blocks.length;
 maxP=Math.max(p,maxP);maxB=Math.max(b/2,maxB);
 if(csv)console.log([q,lambda,g,n/2,b/2,data.blocks.length,p,r.z,r.rank,r.maxRow,attempt].join(','));
}
assert.equal(proved+count,hi-2);
console.error(JSON.stringify({first:3,last:hi,analytic:proved,modular:count,oddColumns:cols,modularColumns:examined,numBlocks,maxP,maxBlock:maxB,extraPrimes:extra}));
