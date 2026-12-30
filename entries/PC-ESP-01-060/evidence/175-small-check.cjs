'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const logs=fs.readFileSync(path.join(__dirname,'175-small.jsonl'),'utf8').trim().split(/\r?\n/).map(JSON.parse);
const g=(x,y)=>y?g(y,x%y):x;
const M=10**8,goal=97*M/100;
const up=(a,b)=>{let t=Math.ceil(a/b);assert.ok(Number.isSafeInteger(t*b)&&t*b>=a&&(t-1)*b<a);return t};
const out={total:0,nodes:0,checks:0,histogram:{},thirds:0,oldNodes:0,oldHistogram:{}};
for(let q=8;q<=4096;q+=2){
 const N=q/2,units=[],w=new Int32Array(N),v=new Int32Array(N),big=[],gain=new Float64Array(N),pres=[];
 const price=Math.floor(M/(3*q));
 for(let r=1;r<N;r+=2)if(g(q,r)===1){
    units.push(r);w[r]=up(M,r)+up(5*M*r,2*q*q);
 }
 const t=logs[out.total++];
 assert.equal(t.q,q);assert.equal(t.count,units.length);assert.deepEqual(t.hits,[]);
 out.oldNodes+=t.nodes;out.oldHistogram[t.depth]=(out.oldHistogram[t.depth]||0)+1;
 for(let x of units){
    let score=0;
    for(let r of units)if(r>1){
       let y=(r*x)%q;if(y>N)y=q-y;
       if(y<x&&w[r]>price*y)score+=w[r]-price*y;
    }
    gain[x]=score;
 }
 let depth=0;
 function walk(hi,cash){
    depth=Math.max(depth,pres.length);out.nodes++;
    if(pres.length>=3){out.thirds++;throw Error('surviving triple at '+q)}
    for(let x of units){
       if(x>=hi||x>cash)break;
       let required=goal-(cash-x)*price;
       out.checks++;
       // Direct multiplication obtains the selected scores and the new row.
       if(pres.length===0&&gain[x]<required)continue;
       big.length=0;
       for(let r of units)if(r>1){
          let y=(r*x)%q;if(y>N)y=q-y;
          if(y<x){let u=w[r]-price*y;if(u>0){big.push(y);v[y]=u}}
          else if(pres.includes(y))required-=w[r];
       }
       if(gain[x]<required)continue;
       big.sort((a,b)=>v[b]*a-v[a]*b);
       let money=cash-x,ok=required<=0;
       for(const y of big){
          if(ok)break;
          if(y>=money){ok=money*v[y]>=required*y;break}
          required-=v[y];money-=y;ok=required<=0;
       }
       if(!ok)continue;
       pres.push(x);walk(x,cash-x);pres.pop();
    }
 }
 walk(N,q);
 out.histogram[depth]=(out.histogram[depth]||0)+1;
 if(q%512===0)console.error(q);
}
assert.equal(out.total,2045);assert.equal(out.total,logs.length);
console.log(JSON.stringify(out,null,2));
