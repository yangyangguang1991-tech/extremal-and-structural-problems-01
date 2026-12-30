'use strict';
const fs=require('node:fs'),path=require('node:path');
const assert=require('node:assert/strict');
const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,'170-'+n+'.json'),'utf8').replace(/^\uFEFF/,''));
const g=read('gap'),s=read('limit'),C=read('cycles'),L=read('base1'),R=read('base2'),D=read('orbits'),T=read('tiny');
const gcd=(a,b)=>b?gcd(b,a%b):a;
for(const p of [...g,...s]){
 assert.equal(p.stuck,null);assert.equal(p.counts.reduce((a,b)=>a+b),p.nodes);
 assert.ok(2*p.largest<p.D);
}
assert.ok(g.some(r=>r.n===18&&r.D===8800&&r.lower===2));
assert.ok(g.some(r=>r.n===18&&r.D===1950&&r.lower===3));
assert.ok(s.some(r=>r.n===16&&r.D===1000&&r.lower===3));
assert.equal(C.N,18);assert.equal(L.N,16);assert.equal(R.N,16);
assert.deepEqual([L.min,L.max,R.min,R.max],[7,205,205,1000]);
for(let row of [C,L,R]){
 for(const k of Object.keys(row.total))assert.equal(row.total[k],row.rows.reduce((s,x)=>s+x[k],0));
 assert.equal(row.total.rawF,row.hits.filter(x=>x.F>=0).length);
 assert.equal(row.total.rawB,row.hits.filter(x=>x.B>=0).length);
 assert.equal(row.total.rawB,0);
}
const qlist=[];
for(let q=7;q<1000;q++){
 let cnt=0;
 for(let j=1;j<q;j++)if(gcd(q,j)===1)cnt++;
 if(cnt>=6)qlist.push(q);
}
assert.deepEqual([...L.rows,...R.rows].map(x=>x.q),qlist);
assert.equal(D.words,C.words);
// The unfiltered word count includes q=8,10 (phi/2 = 2).
// The main search needs at least three distinct unsigned units.
const tooSmall=[],eligible=[];
for(const t of D.roots){
 let units=0;
 for(let j=1;2*j<t[0]&&units<3;j++)if(gcd(j,t[0])===1)units++;
 (units<3?tooSmall:eligible).push(t);
}
assert.deepEqual(tooSmall,[[8,1],[10,1]]);
assert.equal(D.count,C.total.roots+tooSmall.reduce((s,t)=>s+t[1],0));
assert.deepEqual(eligible,C.rows.map(r=>[r.q,r.roots]));
const reps=new Map(),classes=[];
function inverse(a,q){
 for(let j=1;j<q;j++)if(a*j%q===1)return j;
 throw Error('nonunit');
}
for(const {q,X} of C.hits.concat(L.hits,R.hits)){
 assert.equal(X[0],1);assert.ok(q===23||q===25);
 const p=q===23?23:5;
 let tests=0;
 for(let mask=0;mask<2**X.length;mask+=2){
    const A=X.map((x,i)=>(mask>>i)&1?q-x:x);
    let nonzero=true;
    for(let U=1;U<2**X.length;U++){
       let t=0;for(let j=0;j<A.length;j++)if(U>>j&1)t+=A[j];
       if(t%q===0){nonzero=false;break}
    }
    if(!nonzero)continue;
    tests++;
    const code=A.map(a=>A.map(b=>inverse(a,q)*b%q).sort((x,y)=>x-y).join(',')).sort()[0];
    const V=code.split(',').map(x=>inverse(Number(x),q));
    const sum=V.reduce((a,b)=>a+b);
    assert.notEqual(sum%p,0);
    reps.set(q+'-'+code,{q,p,code,inverses:V,sum,residue:sum%p});
 }
 assert.ok(tests>0);classes.push({q,X,tests});
}
assert.deepEqual([...reps.keys()].sort(),T.reps.map(x=>x.q+'-'+x.code).sort());
const counts=JSON.parse(fs.readFileSync(path.join(__dirname,'169-count.json'),'utf8').replace(/^\uFEFF/,'')).concat(read('count'));
assert.equal(counts.length,14);
for(const v of counts){
 let odd=v.m;while(odd%2===0)odd/=2;
 assert.equal(v.byOrbit[1],(odd-1)/2);assert.equal(v.byOrbit.at(-2),(odd-1)/2);
 assert.equal(v.byOrbit.reduce((a,b)=>a+b),v.classes);
}
assert.equal(counts.at(-1).classes,2048);
const free={};for(const k of Object.keys(L.total))free[k]=L.total[k]+R.total[k];
const output={gapNodes:[...g,...s].reduce((t,a)=>t+a.nodes,0),periods:qlist.length,
 words:C.words,unfiltered:D.count,tooSmall,cycles:C.total,free,classes,reps:[...reps.values()],tinySigned:T.summary.reduce((s,x)=>s+x.cnt,0)};
console.log(JSON.stringify(output,null,2));
