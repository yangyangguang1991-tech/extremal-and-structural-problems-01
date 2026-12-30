'use strict';
// Independent checker. No optimizer, floating-point tolerances or Python modules.
// The certificate consists only of nonnegative multipliers with a common denominator.
const fs=require('node:fs'), path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const seq=n=>Array.from({length:n},(_,i)=>i);
const pts=seq(8);
const sets=seq(256).map(m=>pts.filter(i=>m&(1<<i)));
const four=seq(256).filter(m=>sets[m].length===4);
const planes=four.filter(m=>sets[m].reduce((i,j)=>i^j)===0);
assert.equal(four.length,70);assert.equal(planes.length,14);
const sum=row=>row.reduce((s,x)=>s+x,0n);
function parse(str){assert.equal(typeof str,'string');assert.match(str,/^[1-9][0-9]*$/);return BigInt(str)}
const mask=s=>{let n=0;for(const i of s)n|=1<<Number(i);assert.equal(sets[n].join(''),s);return n;};
const base=new Map();
for(let n=0;n<256;n++){
 const u=sets[n],s=u.join('');
 if(u.length===3){
    base.set('T'+s,{rhs:1n,hits:four.filter(m=>(m&n)===n)});
    base.set('F'+s,{rhs:1n,hits:four.filter(m=>(m&n)===0)});
 }
 if(u.length===6)for(const j of u)base.set('H'+s+'.'+j,{rhs:2n,hits:four.filter(m=>(m&n)===m&&(m&(1<<j)))});
}
assert.equal(base.size,280);
for(const row of base.values())assert.equal(row.rhs,BigInt(row.hits.filter(m=>planes.includes(m)).length));
function zeros(){return seq(256).map(()=>0n)}
function checkProof(cert,required,cap,cost,stat){
 const k=required.length;
 assert.equal(cert.length,2);
 const d=parse(cert[0]),r=zeros(),s=seq(k).map(zeros),budget=seq(k).map(()=>0n);let objective=0n;
 const used=new Set();
 for(const [name,value] of cert[1]){
    assert(!used.has(name));used.add(name);
    const y=parse(value);
    if(base.has(name)){
       const {rhs,hits}=base.get(name);
       objective+=y*rhs;
       for(const m of hits)r[m]+=y;
       stat.scalarTerms++;
    }else{
       const match=/^S([1-9][0-9]*)\.([0-9]|1[0-5])$/.exec(name);
       assert(match,name);
       const j=Number(match[1]),i=Number(match[2]);assert(j<k,name);
       for(const m of four)if(sets[m].includes(i%8)===(i<8))s[j][m]+=y;
       budget[j]+=y;stat.siteTerms++;
    }
 }
 assert.equal(objective,d*cost);
 for(const j of seq(k)){
   assert(budget[j]<=d*cap[j]);stat.budgets++;
   for(const m of four){
     assert(r[m]+s[j][m]>=d*required[j][m],j+'/'+m);
     stat.inequalities++;
   }
 }
 stat.proofs++;
}
function counters(){return {proofs:0,scalarTerms:0,siteTerms:0,inequalities:0,budgets:0}}
const plus=(a,b)=>seq(Math.max(a.length,b.length)).map(i=>(a[i]||0n)+(b[i]||0n));
const scale=(a,t)=>a.map(x=>x*t);
const mul=(a,b)=>{
 const r=seq(a.length+b.length-1).map(()=>0n);
 for(const i of seq(a.length))for(const j of seq(b.length))r[i+j]+=a[i]*b[j];
 return r;
};
const square=a=>mul(a,a);
const prod=a=>a.reduce(mul,[1n]);
function checkFamily(key,arr,gap){
 const m=pts.map(i=>{
   const p=BigInt(7-i);
   switch(key){
    case 'A0':return [p,2n*p+1n];
    case 'Am':return [2n*p+1n,p+1n];
    case 'A1':return [p+1n,1n];
    case 'G':return prod(seq(Number(p)).map(()=>[1n,1n]));
    case 'B':return prod(seq([2,2,1,1,1,1,0,0][i]).map(()=>[1n,1n]));
    default:throw Error(key);
   }
 });
 const x=seq(256);
 for(const a of four)x[a]=scale(prod(sets[a].map(i=>m[i])),key==='G'?2n:1n);
 const pair=a=>plus(x[a],x[255-a]);
 const det=scale(prod(m),key==='G'?4n:1n);
 const cb=plus(scale(planes.map(a=>square(x[a])).reduce(plus),7n),scale(det,56n));
 assert.deepStrictEqual(cb,plus(scale(planes.map(a=>square(x[a])).reduce(plus),3n),scale(planes.filter(a=>a<128).map(a=>square(pair(a))).reduce(plus),4n)));
 const lo=['0356','0347','0257','0246','0167','0145','0123'];
 const hi=['0356','0347','0257','0167','0246','0145','0123'];
 const schedule=key==='A0'?lo:key==='G'?['0167','0246','0145','0123']:key==='B'?['0167','0123']:hi;
 const t=[[0n],...schedule.map(s=>pair(mask(s)))];
 if(key==='G'){assert(t[1].every(u=>u%2n===0n));t.splice(1,0,t[1].map(u=>u/2n));}
 assert.deepStrictEqual(t.at(-1),pair(15));
 for(const a of planes)assert(t.some(v=>v.join(',')===pair(a).join(',')),'missing pair');
 const L=t.slice(1).map((u,i)=>plus(u,t[i])),Q=t.slice(1).map((u,i)=>scale(mul(u,t[i]),4n));
 const R=L.map(l=>{const v=seq(256);for(const a of four)v[a]=plus(scale(mul(l,x[a]),4n),scale(square(x[a]),3n));return v;});
 const stat=counters();
 assert.equal(arr.length,gap?1:cb.length);
 for(const p of Q)assert(p.length<=cb.length);
 for(const row of R)for(const m of four)assert(row[m].length<=cb.length);
 for(const j of seq(cb.length)){
    const need=R.map(row=>row.map(a=>a[j]||0n));
    if(gap){
       if(j!==(key==='A0'?1:0))continue;
       for(const row of need)for(const a of four)row[a]-=1n;
    }
    checkProof(arr[gap?0:j],need,Q.map(q=>q[j]||0n),cb[j]-(gap?14n:0n),stat);
 }
 return stat;
}
module.exports={checkProof,counters,seq,pts,mask,sets,four,planes,base};
if(require.main===module){
 const gap=process.argv.includes('--gap');
 const buf=fs.readFileSync(path.join(__dirname,gap?'189-gap.json':'189-dual.json')),data=JSON.parse(buf);
 assert.deepStrictEqual(Object.keys(data).sort(),['A0','A1','Am','B','G']);
 const totals=counters(),byFamily={};
 for(const key of Object.keys(data)){
   const s=checkFamily(key,data[key],gap);byFamily[key]=s;for(const field in totals)totals[field]+=s[field];
 }
 assert.equal(totals.proofs,gap?5:85);
 console.log(JSON.stringify({totals,byFamily,sha256:crypto.createHash('sha256').update(buf).digest('hex')},null,2));
}
