'use strict';
// Verification from raw integer data. All 70 columns and all within-pair swaps are used.
// No floating point LP solution, grouped columns or optimizer is read by this program.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const assert=require('node:assert/strict');
const data=fs.readFileSync(path.join(__dirname,'190-dual.json'));
const archive=JSON.parse(data),seq=n=>Array.from({length:n},(_,j)=>j),bits=seq(8);
assert.deepStrictEqual(Object.keys(archive).sort(),['L','R']);
const items=m=>bits.filter(i=>m>>i&1);
const A=seq(256).filter(m=>items(m).length===4);
const P=A.filter(m=>items(m).reduce((s,i)=>s^i)===0);
assert.equal(P.length,14);
const pairWeights=[0,85,195,51,15]; // 0246,0167,0145,0123
for(const m of pairWeights.slice(1))assert(P.includes(m));
const mask=s=>{
 const v=Array.from(s).reduce((a,j)=>a|(1<<Number(j)),0);
 assert.equal(items(v).join(''),s);return v;
};
const pos=s=>{assert.equal(typeof s,'string');assert.match(s,/^[1-9][0-9]*$/);return BigInt(s)};
const images=A.map(m=>seq(16).map(b=>items(m).reduce((v,i)=>v|(1<<(i^((b>>(i>>1))&1))),0)));
for(const r of images)assert(r.every(x=>A.includes(x)));
const cache=new Map();
function unpack(id){
 if(cache.has(id))return cache.get(id);
 let cost,j=-1,f;
 const m=/^([TF])([0-7]{3})$/.exec(id),n=/^H([0-7]{6})\.([0-7])$/.exec(id);
 if(m){
   const t=mask(m[2]);f=m[1]==='T'?(a=>(a&t)===t):(a=>(a&t)===0);cost=1n;
 }else if(n){
   const h=mask(n[1]),bit=1<<Number(n[2]);assert(h&bit);cost=2n;
   f=a=>!!(a&bit)&&(a&h)===a;
 }else{
   const p=/^S([1-7])\.([0-9]|1[0-5])$/.exec(id);assert(p,id);
   j=Number(p[1]);cost=0n;const k=Number(p[2]);
   f=a=>!!(a&(1<<(k%8)))===(k<8);
 }
 if(j<0)assert.equal(BigInt(P.filter(f).length),cost);
 const hit=images.map(img=>BigInt(img.filter(f).length));
 const out={cost,j,hit};cache.set(id,out);return out;
}
const pascal=[[1n]];
for(let n=1;n<=16;n++)pascal.push(seq(n+1).map(i=>(pascal[n-1][i]||0n)+(pascal[n-1][i-1]||0n)));
const sum=(p,q)=>p.map((v,j)=>v+q[j]),zero=[0,0,0];
const counters={systems:0,terms:0,inequalities:0,budgets:0,strict:0,constantIdentities:0};
function check(side){
 const left=side==='L',h=left?[2,1,0]:[0,1,0],deg=left?[6,9,12]:[8,9,12];
 // A/B, B/C, C/D are XT,Y,T on L and T,Y,XT on R.
 const ratios=left?[[1,0,1],[0,1,0],[0,0,1]]:[[0,0,1],[0,1,0],[1,0,1]];
 const exp=bits.map(i=>ratios.slice(i>>1).reduce(sum,zero));
 const X=new Map(A.map(m=>[m,items(m).map(i=>exp[i]).reduce(sum,zero)]));
 const nodes=[[]];  // each element in a node contributes one unscaled weight
 for(let i=1;i<=4;i++){
    const pair=j=>j?[pairWeights[j],255-pairWeights[j]]:[];
    nodes.push([...pair(i-1),...pair(i)],[...pair(i),...pair(i)]);
 }
 for(const a of P){
    const sig=m=>X.get(m).join(',');
    const c=[sig(a),sig(255-a)].sort();
    assert(pairWeights.slice(1).some(m=>[sig(m),sig(255-m)].sort().join('/')===c.join('/')));
 }
 const weights=(a,b)=>sum(h,sum(X.get(a),X.get(b)));
 for(const a of A)for(const b of A)assert(weights(a,b).every((x,i)=>x<=deg[i]));
 const lookup=archive[side];let read=0;
 for(let u=0;u<=deg[0];u++)for(let v=0;v<=deg[1];v++)for(let t=0;t<=deg[2];t++){
    const posid=side+':'+[u,v,t].join(',');
    const proof=lookup[read++];assert.equal(proof.length,2,posid);
    const d=pos(proof[0]),f=16n*d,sc=seq(70).map(()=>0n);
    const site=seq(8).map(()=>seq(70).map(()=>0n)),bill=seq(8).map(()=>0n);
    let cost=0n;const used=new Set();
    for(const [id,val] of proof[1]){
       assert(!used.has(id));used.add(id);
       const rec=unpack(id),y=pos(val);
       const out=rec.j<0?sc:site[rec.j];
       if(rec.j>=0)bill[rec.j]+=y;
       cost+=rec.cost*y;
       for(let k=0;k<70;k++)out[k]+=y*rec.hit[k];
       counters.terms++;
    }
    // Coefficient of a product of two unscaled four-set weights times H.
    const C=(a,b)=>{
       const [i,j,k]=weights(a,b);
       return (pascal[i][u]||0n)*(pascal[j][v]||0n)*(pascal[k][t]||0n);
    };
    const sumC=(a,J)=>J.reduce((s,b)=>s+C(a,b),0n);
    const value=28n*P.reduce((s,a)=>s+C(a,a),0n)+224n*C(15,240);
    assert.equal(cost,value*d,posid);
    counters.constantIdentities++;
    for(let j=0;j<8;j++){
       const lo=nodes[j],hi=nodes[j+1],cap=4n*lo.reduce((s,a)=>s+sumC(a,hi),0n);
       assert(bill[j]<=d*cap,posid+' budget '+j);counters.budgets++;
       const combined=lo.concat(hi);
       for(let k=0;k<70;k++){
          const a=A[k],rhs=8n*sumC(a,combined)+12n*C(a,a);
          const rem=sc[k]+site[j][k]-f*rhs;
          assert(rem>=0n,posid+' interval '+j+' mask '+a);
          if(rem>0n)counters.strict++;
          counters.inequalities++;
       }
    }
    counters.systems++;
 }
 assert.equal(read,lookup.length);return read;
}
const cases={L:check('L'),R:check('R')};
assert.equal(cases.L,910);assert.equal(cases.R,1170);
assert.equal(counters.inequalities,1164800);
console.log(JSON.stringify({cases,...counters,sha256:crypto.createHash('sha256').update(data).digest('hex')},null,2));
