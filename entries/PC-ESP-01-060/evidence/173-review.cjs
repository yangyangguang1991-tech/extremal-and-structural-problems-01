'use strict';
const fs=require('node:fs'),path=require('node:path'),a=require('node:assert/strict');
const load=f=>fs.readFileSync(path.join(__dirname,'173-'+f),'utf8').trim();
const json=f=>JSON.parse(load(f+'.json'));
const gcd=(u,v)=>v?gcd(v,u%v):u;
const readCS=load("margin.jsonl").split(/\r?\n/).map(JSON.parse);
const js=json('fraction'),box=json('box'),alt=json('box2');
a.deepEqual([box.first,box.last,box.tests],[alt.L,alt.R,alt.total]);
a.equal(box.worst[0].e<1e9,true);a.equal(alt.worst.value<alt.scale,true);a.deepEqual(box.misses,[]);
const U=(q,x)=>{for(let i=1;i<q;i++)if(x*i%q===1)return i;throw Error("nonunit")};
function endpoint(q,A){
  // Fixed point, outward. Multiplication and division are unbounded integers.
  const D=10n**14n,Q=BigInt(q)**2n;
  let least=null,row=null;
  for(const x of A){
    let sum=0n;
    for(const y of A)if(x!==y){
      const j=x*U(q,y)%q,r=BigInt(Math.min(j,q-j));
      a.ok(r>=2n);
      const z=r*r,d=r*(39n*Q*Q-65n*Q*z+30n*z*z);
      sum+=(39n*D*Q*Q+d-1n)/d;
    }
    if(least===null||sum<least){least=sum;row=x}
  }
  return {q,A,row,upperNumerator:least.toString(),fails:least<D};
}
function check(hits){
 const good=[],err=[],cache=new Set();
 for(let {q,A} of hits){
   a.ok(A.length>=3&&A.every((x,i)=>x*2<q&&x>0&&gcd(q,x)===1&&(!i||x>A[i-1])));
   a.ok(100*A.reduce((s,x)=>s+x)<=101*q);
   const key=q+' '+A.join(',');a.ok(!cache.has(key));cache.add(key);
   const k=A.length,R=A.slice(0,k-1).every((x,i)=>x===2**i);
   if(R&&q===2**k-1&&A.at(-1)===2**(k-1)-1){good.push(q);continue}
   if(R&&q===2**k+1&&A.at(-1)===2**(k-1)){err.push({q,reason:'cotangent'});continue}
   const x=endpoint(q,A);a.ok(x.fails);err.push(x);
 }
 good.sort((a,b)=>a-b);
 a.deepEqual(good,[7,15,31,63,127,255,511,1023]);
 return {records:cache.size,good,err};
}
const sum=(A,k)=>A.reduce((s,r)=>s+r[k],0);
a.equal(js.by.length,1017);a.equal(readCS.length,1017);
for(let q=7;q<=1023;q++){
  const t=readCS[q-7],v=js.by[q-7];let size=0;
  for(let x=1;2*x<q;x++)if(gcd(x,q)===1)size++;
  for(let row of [t,v])a.deepEqual([row.q,row.B,row.N],[q,Math.floor(101*q/100),size]);
  a.equal(t.nodes,t.steps+1);a.ok(t.tests>=t.steps);
  a.equal(v.leaf,js.hits.filter(r=>r.q===q).length);
}
const cs=check(readCS.flatMap(t=>t.hits.map(A=>({q:t.q,A})))),second=check(js.hits);
const support1=cs.err.filter(t=>t.fails).length,support2=second.err.filter(t=>t.fails).length;
const proof={small:{first:7,last:1023,moduli:1017,fixedPointScale:'100000000000000',
 increasing:{nodes:sum(readCS,'nodes'),tests:sum(readCS,'tests'),depth:Math.max(...readCS.map(t=>t.maxSize)),taylor:support1,...cs},
 fractional:{nodes:sum(js.by,'visits'),tests:sum(js.by,'comparisons'),depth:Math.max(...js.by.map(t=>t.deepest)),taylor:support2,...second}},
 middle:{first:box.first,last:box.last,pairs:box.tests,maxima:[box.worst[0],alt.worst]}};
console.log(JSON.stringify(proof,null,2));
