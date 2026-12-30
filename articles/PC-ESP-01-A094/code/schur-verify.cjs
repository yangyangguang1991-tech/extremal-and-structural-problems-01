"use strict";
const check=require("node:assert/strict");
const cert=JSON.parse(require("node:fs").readFileSync("schur-tree.json","utf8"));
const values=[];
for(let a=1;a<=502;a++){
    let n=a, d=[];
    for(let j=0;j<3;j++){
        let b=(n+3)%7-3;
        d.push(b);
        n=(n-b)/7;
    }
    check(n===0||n===1);
    const f=k=>d[0]+k*(d[1]+k*(d[2]+k*n));
    check.equal(f(7),a);
    const w=[3,4,5,6].map(f);
    if(w.every((t,i)=>1<=t && t<=(i+3)*(i+4)*(i+5)-2))values.push([...w,f(1000)]);
}
check.equal(values.length,cert.vertices);
const loc=new Map(values.map((a,i)=>[a[4],i]));
check.equal(loc.size,values.length);
const near=values.map(()=>[]);
let edges=0;
for(let i=0;i<values.length;i++)for(let j=0;j<values.length;j++){
    const a=values[i],b=values[j];
    if([0,1,2,3].some(k=>a[k]===b[k]))continue;
    const s=999*a[4]+b[4];
    check(Number.isSafeInteger(s));
    if(!loc.has(s))continue;
    const h=loc.get(s);
    check(i!==h && j!==h);
    near[i].push(j,h);near[j].push(h,i);near[h].push(i,j);
    edges++;
}
check.equal(edges,cert.edges);
let pos=0,leaves=0;
// The list is a stack, independently of the generator's queue.
function contradiction(domain,fixed){
    const pending=[fixed];
    while(pending.length){
        const k=pending.pop(), c=domain[k], adj=near[k];
        check(c===1||c===2||c===4);
        for(let j=adj.length-2;j>=0;j-=2){
            const a=adj[j],b=adj[j+1];
            if(domain[a]!==c && domain[b]!==c)continue;
            let z=domain[a]===c?b:a;
            if((domain[z]&c)===0)continue;
            domain[z]&=7-c;
            if(!domain[z])return true;
            if((domain[z]&(domain[z]-1))===0)pending.push(z);
        }
    }
    return false;
}
function walk(domain,used){
    const pivot=cert.proof[pos++];
    check(Number.isInteger(pivot) && pivot>=0 && pivot<values.length);
    check((domain[pivot]&(domain[pivot]-1))!==0);
    let children=0;
    for(let col=0;col<Math.min(used+1,3);col++){
        if((domain[pivot]&(1<<col))===0)continue;
        const next=domain.slice();
        next[pivot]=1<<col;
        children++;
        if(contradiction(next,pivot)){
            check.equal(cert.proof[pos++],-1);
            leaves++;
        }else{
            walk(next,Math.max(used,col+1));
        }
    }
    check(children>0);
}
walk(new Uint8Array(values.length).fill(7),0);
check.equal(pos,cert.nodes);
check.equal(pos,cert.proof.length);
console.log(JSON.stringify({vertices:values.length,edges,nodes:pos,leaves}));
