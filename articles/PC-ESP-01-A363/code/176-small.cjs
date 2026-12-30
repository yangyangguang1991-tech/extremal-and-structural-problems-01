'use strict';
// Check all odd multiples of 15 through 4095 with the inclusive budget.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const older=fs.readFileSync(path.join(__dirname,'174-desc.jsonl'),'utf8').trim().split(/\r?\n/).map(JSON.parse);
const g=(a,b)=>b?g(b,a%b):a;
const M=100000000;
function up(a,b){
 const c=Math.ceil(a/b);
 assert.ok(Number.isSafeInteger(c*b)&&(c-1)*b<a&&a<=c*b);
 return c;
}
const rows=[];
function test(q){
 const units=[],w=[],near=[],all=[],price=Math.floor(M/(3*q));
 for(let i=1;i<q/2;i++)if(g(i,q)===1){units.push(i);w[i]=up(M,i)+up(5*M*i,2*q*q)}
 // Biject directly by multiplication; no inverse table.
 for(const x of units){
   const weights=new Int32Array((q+1)/2),items=[];
   for(let j=1;j<units.length;j++){
     const r=units[j],y0=x*r%q,y=Math.min(y0,q-y0);
     weights[y]=w[r];
     const v=w[r]-price*y;
     if(v>0&&y<x)items.push([y,v]);
   }
   items.sort(([a,t],[b,u])=>u*a-t*b);
   for(let j=1;j<items.length;j++)assert.ok(items[j][0]*items[j-1][1]>=items[j-1][0]*items[j][1]);
   all[x]=weights;near[x]=items;
 }
 let nodes=0,attempts=0,max=0,chosen=[],hits=[];
 function fits(x,h,money){
   let need=M-price*money;
   for(let y of chosen)need-=all[x][y];
   if(need<=0)return true;
   for(const [y,v] of near[x]){
     if(y>h)continue;
     if(y>=money)return v*money>=y*need;
     need-=v;money-=y;
     if(need<=0)return true;
   }
   return false;
 }
 function visit(i,money){
   nodes++;max=Math.max(max,chosen.length);
   if(chosen.length>=3&&chosen.every(x=>fits(x,0,0)))hits.push(chosen.slice().reverse());
   let last=0;
   for(;i>=0;i--){
     let x=units[i];
     if(x>money)continue;
     if(last===0||x*4<last*3){
       if(!chosen.every(z=>fits(z,x,money)))break;
       last=x;
     }
     attempts++;
     if(!fits(x,x-1,money-x))continue;
     if(!chosen.every(z=>fits(z,x,money)))break;
     chosen.push(x);visit(i-1,money-x);chosen.pop();
   }
 }
 visit(units.length-1,q);
 const old=older[q-7];assert.equal(old.q,q);
 assert.deepEqual(hits.filter(a=>a.reduce((u,v)=>u+v,0)<q),old.hits);
 return {q,nodes,attempts,max,hits};
}
for(let q=15;q<=4096;q+=30)rows.push(test(q));
const total=k=>rows.reduce((s,r)=>s+r[k],0);
console.log(JSON.stringify({count:rows.length,nodes:total('nodes'),attempts:total('attempts'),hits:rows.flatMap(r=>r.hits.map(a=>[r.q,a])),rows}));
