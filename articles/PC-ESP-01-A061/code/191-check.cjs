'use strict';
// Exact independent reconstruction by products of truncated polynomials.
// The first two coefficients in the individual perturbation capture the
// nominal and linear terms. All higher orders are bounded in the text.
const assert=require('node:assert/strict'),crypto=require('node:crypto'),fs=require('node:fs'),path=require('node:path');
const {checkProof,counters,seq,pts,sets,four,planes}=require('./189-check.cjs');
const buf=fs.readFileSync(path.join(__dirname,'191-dual.json')),cert=JSON.parse(buf);
const choices=[["A",[8,7,6,5,4,3,2,1],800,0],["B",[31,20,12,7,6,4,3,1],800,0],["C",[50,40,31,22,9,6,4,1],400,0],["D",[50,7,6,5,4,3,2,1],400,1],["E",[100,13,11,10,9,6,4,2],400,1],["F",[100,11,9,8,7,6,4,3],400,1]];
assert.deepStrictEqual(Object.keys(cert).sort(),choices.map(x=>x[0]).sort());
const sum=(a,b)=>a.map((v,k)=>v+b[k]);
const mul=(a,b)=>[a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[1]*b[1]+a[2]*b[0]];
const scale=(a,s)=>a.map(v=>s*v);
const Z=[0n,0n,0n],I=[1n,0n,0n];
const pairSum=([u,v],[x,y])=>[sum(u,x),sum(v,y)];
const pairMul=([u,v],[x,y])=>[mul(u,x),sum(mul(u,y),mul(v,x))];
const square=a=>pairMul(a,a);
const times=(a,s)=>a.map(v=>scale(v,s));
const rc=counters(),groups=[];
for(const [name,a,n,ray] of choices){
 const N=BigInt(n),D=N**8n,remainder=(N+1n)**8n-D-8n*N**7n;
 const proofs=cert[name];let read=0;
 assert(a.every((t,i)=>t>0&&(!i||N*BigInt(a[i-1])>(N+1n)*BigInt(t))));
 for(let p=0;p<=(ray?2:0);p++)for(let dir=-1;dir<8;dir++){
   const mu=pts.map(i=>{const t=BigInt(a[i]),v=[t,ray&&i===0?t:0n,0n];return [v,i===dir?v:Z];});
   const product=m=>sets[m].map(i=>mu[i]).reduce(pairMul,[I,Z]);
   const w=seq(256).map(product),rho=m=>pairSum(w[m],w[255-m]);
   const flags=planes.filter(m=>m&1).sort((m,j)=>Number(rho(m)[0][0]-rho(j)[0][0]));
   assert.equal(flags.length,7);assert.equal(flags.at(-1),15);
   assert(flags.every((m,i)=>!i||rho(m)[0][0]>rho(flags[i-1])[0][0]));
   const chain=[[Z,Z],...flags.map(rho)];
   const target=pairSum(times(planes.map(m=>square(w[m])).reduce(pairSum),7n),times(w[255],56n));
   const rhs=row=>D*row[0][p]+8n*N**7n*row[1][p];
   const shrink=p===0?D:0n;
   const cap=seq(7).map(i=>rhs(times(pairMul(chain[i],chain[i+1]),4n)));
   const required=seq(7).map(i=>{
     const endpoints=flags.slice(Math.max(0,i-1),i+1);
     const linear=times(pairSum(chain[i],chain[i+1]),4n);
     return seq(256).map(m=>{
       if(sets[m].length!==4)return 0n;
       const row=pairSum(pairMul(linear,w[m]),times(square(w[m]),3n));
       const active=endpoints.some(f=>m===f||m===255-f);
       return rhs(row)-shrink+(active?0n:remainder*row[0][p]);
     });
   });
   checkProof(proofs[read++],required,cap,rhs(target)-14n*shrink,rc);
 }
 assert.equal(read,proofs.length);groups.push({name,proofs:read,denominator:n,ray:!!ray});
}
console.log(JSON.stringify({groups,...rc,sha256:crypto.createHash('sha256').update(buf).digest('hex')},null,2));
