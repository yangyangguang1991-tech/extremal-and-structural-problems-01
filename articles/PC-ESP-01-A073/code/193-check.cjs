'use strict';
// Run with no arguments for all four branches, or specify L R A B individually.
const assert=require('node:assert/strict');
const {verify}=require('./192-check.cjs');
const opts={
 L:[[[1,1,2],[0,1,1],[0,0,1]],false,[1,2,1],3900,53],
 R:[[[1,1,2],[1,1,1],[1,0,1]],true,[0,0,0],6175,44],
 A:[[[1,1,4],[0,1,2],[0,0,1]],false,[1,2,0],6750,0],
 B:[[[1,1,3],[1,1,2],[0,1,2]],true,[0,0,0],10621,0]
};
const keys=process.argv.length>2?process.argv.slice(2):Object.keys(opts);
assert.equal(new Set(keys).size,keys.length);
const branches={},totals={proofs:0,inequalities:0,budgets:0,gaps:0};
for(const key of keys){
 assert(Object.hasOwn(opts,key));
 const [xyz,swap,lift,count,gaps]=opts[key];
 const labels=['0167',...(swap?['0356']:[]),'0246','0145','0123'];
 const d=verify({xyz,swap,lift,labels,file:'193-'+key+'.json',allow:key==='L'||key==='R'});
 assert.equal(d.proofs,count);assert.equal(d.gaps,gaps);
 if(gaps)assert(BigInt(d.maxShareNumerator)<BigInt(d.maxShareDenominator));
 for(const prop of Object.keys(totals))totals[prop]+=d[prop];
 branches[key]=d;
}
console.log(JSON.stringify({totals,branches},null,2));
