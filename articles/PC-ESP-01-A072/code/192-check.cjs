'use strict';
// Independent integer verifier for Schmidt spectra of three qubit pairs.
// The only cross-file call implements the inequality rows of manuscript 189.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const assert=require('node:assert/strict');
const {checkProof,counters,seq,pts,sets,mask,four,planes,base}=require('./189-check.cjs');
const sum=a=>a.reduce((x,y)=>x+y,0n), times=(v,n)=>v.map(e=>n*e);
const add=(...a)=>a[0].map((_,k)=>a.reduce((s,x)=>s+x[k],0));
const vectors=(x,y,z,swap)=>{
 const rows=[add(x,y,z),add(x,y),add(x,z),x,add(y,z),y,z,times(z,0)];
 if(swap)[rows[3],rows[4]]=[rows[4],rows[3]];
 for(let i=1;i<8;i++)assert(rows[i].every((e,j)=>e<=rows[i-1][j]),'descending order');
 return rows;
};
function binom(n){
 const tab=[[1n]];
 for(let i=1;i<=n;i++)tab.push(seq(i+1).map(k=>(tab[i-1][k]||0n)+(tab[i-1][k-1]||0n)));
 return tab;
}
function verify({xyz,swap,lift,labels,file,allow=false,onGap=null}){
 const mu=vectors(...xyz,swap),power=seq(256);
 for(const m of four)power[m]=add(...sets[m].map(i=>mu[i]));
 const det=add(...mu);
 assert.deepEqual(det,times(add(...xyz),4));
 for(const m of four)assert.deepEqual(add(power[m],power[m^255]),det);
 const pair=m=>[power[m].join('/'),power[m^255].join('/')].sort().join(',');
 const flags=labels.map(mask);
 assert.deepEqual(new Set(flags.map(pair)),new Set(planes.map(pair)));
 assert.equal(flags.at(-1),15);
 const kp=flags.map(m=>[m,255-m]),nodes=[[]];
 for(const v of kp)nodes.push((nodes.length===1?[]:nodes.at(-1).slice(0,2)).concat(v),v.concat(v));
 const steps=nodes.length-1;
 const degree=add(times(power[15],2),lift);
 const dims=degree.map(v=>v+1);
 const tab=binom(Math.max(...degree));
 const terms=[],id=new Map();
 const index=v=>{
   const e=add(v,lift);
   assert(e.every((x,j)=>Number.isInteger(x)&&x>=0&&x<=degree[j]));
   const key=e.join('/');
   if(!id.has(key)){id.set(key,terms.length);terms.push(e);}
   return id.get(key);
 };
 const sq=seq(256);
 for(const m of four)sq[m]=index(times(power[m],2));
 const d=index(det);
 const nodesByCol=nodes.map(q=>four.map(m=>q.map(a=>index(add(power[m],power[a])))));
 const caps=seq(steps).map(j=>nodes[j].flatMap(a=>nodes[j+1].map(b=>index(add(power[a],power[b])))));
 const cb=planes.filter(m=>m<128).map(m=>[m,255-m]).flatMap(v=>v.flatMap(a=>v.map(b=>index(add(power[a],power[b])))));
 const allowance=[];
 if(allow)for(const k of [0,1,2]){
   const x=xyz[(k+1)%3],y=xyz[(k+2)%3],z=xyz[k];
   // z^4 (x^2-y^2)^2 ((xy)^2-1)^2
   for(let i=0;i<=2;i++)for(let j=0;j<=2;j++){
    const exp=add(times(z,4),times(x,2*(i+j)),times(y,2*(2-i+j)));
    allowance.push([index(exp),[1n,-2n,1n][i]*[1n,-2n,1n][j]]);
   }
 }
 const buf=fs.readFileSync(path.join(__dirname,file));
 const certs=JSON.parse(buf);
 assert.equal(certs.length,dims.reduce((a,x)=>a*x,1));
 const stat=counters();let gaps=0,best=0n,divisor=1n;
 for(const [n,proof] of certs.entries()){
   let r=n;
   const ix=dims.map(()=>0);
   for(let i=dims.length-1;i>=0;i--){ix[i]=r%dims[i];r=Math.floor(r/dims[i]);}
   assert.equal(r,0);
   const val=terms.map(a=>a.reduce((u,t,i)=>u*(tab[t][ix[i]]||0n),1n));
   const at=a=>sum(a.map(k=>val[k]));
   const bs=planes.reduce((z,m)=>z+val[sq[m]],0n);
   const cost=28n*bs+224n*val[d];
   assert.equal(cost,16n*at(cb)+12n*bs);
   const lg=nodesByCol.map(row=>row.map(at));
   const required=seq(steps).map(j=>{
     const w=[];
     for(const [i,m] of four.entries())w[m]=8n*(lg[j][i]+lg[j+1][i])+12n*val[sq[m]];
     return w;
   });
   const cap=caps.map(v=>4n*at(v));
   const extra=sum(allowance.map(([p,t])=>t*val[p]));
   assert(extra>=0n);
   const den=BigInt(proof[0]);
   const excess=sum(proof[1].map(([key,t])=>(base.get(key)?.rhs||0n)*BigInt(t)))-den*cost;
   assert(excess>=0n&&excess<=den*extra,'price at '+ix);
   let full=proof;
   if(excess>0n){
     gaps++;
     if(onGap)onGap(ix,excess,den);
     if(excess*divisor>best*den*extra){best=excess;divisor=den*extra;}
     // Fill the price up to the stated integer bound using an unused nonnegative amount on T012.
     const rest=den*extra-excess;
     const copy=proof[1].map(v=>v.slice()),t=copy.find(x=>x[0]==='T012');
     if(t)t[1]=String(BigInt(t[1])+rest);
     else if(rest>0n)copy.push(['T012',String(rest)]);
     full=[proof[0],copy];
   }
   checkProof(full,required,cap,cost+(excess?extra:0n),stat);
   if(n===0){
     assert.equal(excess,0n);
     assert.equal(cost,616n);
     assert.deepEqual(cap,[0n,32n,...seq(steps-2).map(()=>64n)]);
     required.forEach((v,i)=>four.forEach(m=>assert.equal(v[m],i===0?28n:i===1?60n:76n)));
   }
 }
 return {dims,steps,...stat,gaps,maxShareNumerator:String(best),maxShareDenominator:String(divisor),sha256:crypto.createHash('sha256').update(buf).digest('hex')};
}
module.exports={verify};
if(require.main===module){
 const r=verify({xyz:[[1,1],[1,1],[0,1]],swap:true,lift:[0,0],labels:['0167','0246','0145','0123'],file:'192-dual.json'});
 assert.equal(r.proofs,247);
 console.log(JSON.stringify(r,null,2));
}
