'use strict';
const fs=require('node:fs'),path=require('node:path'),a=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const read=(f,ext)=>fs.readFileSync(path.join(__dirname,'171-'+f+'.'+ext),'utf8').trim();
const one=f=>JSON.parse(read(f,'json'));
const many=f=>read(f,'jsonl').split(/\r?\n/).map(JSON.parse);
const total=(xs,f=x=>x)=>xs.reduce((s,x)=>s+f(x),0);
function phi(d){
 let n=d;
 for(let p=2;p*p<=d;p++)if(d%p===0){
   n=n/p*(p-1);while(d%p===0)d/=p;
 }
 return d===1?n:n/d*(d-1);
}
function record(rows){
 return {periods:rows.length,active:rows.filter(x=>x.nodes>0).length,
  visits:total(rows,x=>x.nodes),weightedCuts:total(rows,x=>x.cuts??x.dual),hits:total(rows,x=>x.hits.length)};
}
function checkPeriod(f,lo,end){
 const rows=many(f),start=2*lo+1;a.equal(rows.length,end-start+1);
 for(const [j,x] of rows.entries()){
   a.equal(x.q,j+start);
   const n=phi(x.q)/2;
   a.equal(x.nodes>0,n>=lo);
   if(f==='rerun'){
     a.equal(x.lo,lo);a.equal(x.hi,lo+1);a.equal(x.roots,+(n>=lo));a.equal(x.leaf,0);
   }else{
     a.equal(x.n,n);a.equal(x.visited.length,lo+2);a.equal(x.nodes,total(x.visited));
     a.ok(x.cuts<=x.dual);a.equal(x.visited[1],+(n>=lo));
     for(let i=0;i<=lo+1;i++)a.ok(x.kept[i]+x.dead[i]<=x.visited[i]);
   }
   a.deepEqual(x.hits,[]);
 }
 return record(rows);
}
const main=checkPeriod('main',17,1949),wide=checkPeriod('wide',19,3499),rerun=checkPeriod('rerun',17,1949);
const gap=one('gap'),w=one('words'),w2=one('wordcheck'),thin=one('thin');
a.equal(gap.nodes,total(gap.depth));a.deepEqual([gap.n,gap.D,gap.h],[20,3500,3]);a.ok(gap.largest*2<gap.D);
a.deepEqual([w.MAX,w.limit],[20,165000]);a.equal(total(w.neck),w2.necklaces);
for(let k=2;k<=20;k++)a.equal(w.rotations[k],2**k-1);
a.equal(total(w.tries),w2.tried);a.equal(total(w.cycles),w2.chordFree);
a.equal(total(w.seeds),w2.checked);a.equal(thin.count,w2.checked);
a.equal(total(thin.tally)+total(thin.rounds),thin.count);
const root=many('roots'),seeds=many('seeds'),traces=many('cycles');
a.equal(root.length,w.periods);a.equal(w2.periods,w.periods);
a.equal(seeds.length,thin.ns);a.equal(traces.length,thin.ns);
a.equal(root.at(-1).q,w.maxQ);a.equal(seeds.at(-1).q,thin.largest);
let sets=new Map();
for(let [rows,tally,first] of [[root,w.seeds,true],[seeds,thin.tally,false]]){
 let sizes=Array(21).fill(0),last=38;
 for(let {q,roots} of rows){
   a.ok(q>last&&q<w.limit);last=q;
   const S=new Set();
   for(let X of roots){
      const key=X.join(',');
      a.ok(!S.has(key));S.add(key);sizes[X.length]++;
      if(!first)a.ok(sets.get(q).has(key));
      a.equal(X[0],1);a.ok(X.length>=2&&X.length<=20);
      a.equal(new Set(X).size,X.length);
      let has3=false;
      for(let i=0;i<X.length;i++){
         const v=X[i],u=X[(i+1)%X.length],norm=z=>Math.min(z%q,q-z%q);
         a.ok(v>0&&2*v<q);
         a.ok(u===norm(2*v)||u===norm(3*v));
         if(u===norm(3*v))has3=true;
      }
      a.ok(has3);
   }
   if(first)sets.set(q,S);
 }
 a.deepEqual(sizes,tally);
}
let byQ={},bySize={};
for(let [i,row] of traces.entries()){
 const {q,roots}=seeds[i];a.equal(q,row.q);a.equal(roots.length,row.roots);
 a.deepEqual([row.lo,row.hi],[19,20]);a.ok(row.nodes>=row.roots);
 a.equal(row.hits.length,row.leaf);if(row.leaf)byQ[q]=row.leaf;
 for(let X of row.hits){
   a.ok(X.length===19||X.length===20);
   a.ok(roots.some(R=>R.every((x,j)=>X[j]===x)));
   bySize[X.length]=(bySize[X.length]||0)+1;
 }
}
const cycles=record(traces),end=one('end');
a.deepEqual(byQ,end.byQ);a.equal(cycles.hits,end.counts.sets);a.deepEqual(end.remaining,[]);
a.deepEqual([end.counts.directPass,end.counts.inversePass],[0,0]);
for(const [name,files] of [['end',['171-cycles.jsonl','171-rerun.jsonl']],['sharp',[]],['count',[]]]){
 const r=execFileSync(process.execPath,[path.join(__dirname,'171-'+name+'.cjs'),...files],{encoding:'utf8'});
 a.deepEqual(JSON.parse(r),one(name));
}
const counts=one('count');
for(const [i,t] of counts.entries()){
 a.equal(t.m,17+i);a.equal(t.q,2**t.m-1);a.equal(t.tot,phi(t.q));
 a.equal(t.classes*t.m,t.tot);a.equal(total(t.counts),t.classes);
}
const test=many('selftest');
a.deepEqual(test.map(t=>t.max),[18,20]);
const self={states:total(test,x=>x.states),residues:total(test,x=>x.entries),cuts:total(test,x=>x.reject)};
console.log(JSON.stringify({main,wide,rerun,gapNodes:gap.nodes,wordCheck:w2,usedSeeds:total(thin.tally),cycles,bySize,periodsWithLeaves:Object.keys(byQ).length,final:end.counts,self,classes:counts.map(t=>t.classes),lower:one('sharp')},null,2));
