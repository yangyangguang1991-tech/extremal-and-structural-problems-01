'use strict';
// Standalone verifier for the two complete families. Only Node.js built-ins.
// The three JSON files are the sole inputs. No code from 189, 192 or 193 is called.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const hashes={};
function read(name){
 const b=fs.readFileSync(path.join(__dirname,name));
 hashes[name]=crypto.createHash('sha256').update(b).digest('hex');
 return JSON.parse(b);
}
const replacements=read('195-dual.json');
assert.deepEqual(Object.keys(replacements).sort(),['L','R']);
const range=n=>Array.from({length:n},(_,i)=>i);
const V=range(8);
const subsets=n=>range(256).map(m=>V.filter(i=>m>>i&1).join('')).filter(s=>s.length===n);
const F=subsets(4).sort(), complement=t=>V.filter(i=>!t.includes(i)).join('');
const sub=(t,f)=>[...t].every(i=>f.includes(i));
const xor=f=>[...f].reduce((x,j)=>x^Number(j),0);
const planes=F.filter(f=>xor(f)===0);
assert.equal(F.length,70);assert.equal(planes.length,14);
const scalar=new Map(), site=[];
function register(t,p,h){
 const indices=range(70).filter(j=>p(F[j]));
 assert.equal(indices.filter(i=>!xor(F[i])).length,h);
 scalar.set(t,[indices,BigInt(h)]);
}
for(const t of subsets(3)){
 register('T'+t,f=>sub(t,f),1);
 register('F'+t,f=>sub(f,complement(t)),1);
}
for(const t of subsets(6))for(const i of t)register('H'+t+'.'+i,f=>f.includes(i)&&sub(f,t),2);
assert.equal(scalar.size,280);
for(const i of range(16))site.push(range(70).filter(j=>F[j].includes(i%8)===(i<8)));
const Q=F.map(f=>sub('012',f)?(f==='0124'?3n:1n):0n);
assert.deepEqual(Q.filter(x=>x>0n),[1n,3n,1n,1n,1n]);
const pos=t=>{assert.equal(typeof t,'string');assert(/^[1-9]\d*$/.test(t));return BigInt(t);};
const sum=a=>a.reduce((s,v)=>s+v,0n);
const add=(...xs)=>range(3).map(i=>xs.reduce((v,x)=>v+x[i],0));
const times=(w,n)=>w.map(x=>x*n);
function choose(n,k){
 if(n<k)return 0n;
 let v=1n;
 for(let j=1;j<=k;j++)v=v*BigInt(n+1-j)/BigInt(j);
 return v;
}
function run(branch){
 const left=branch==='L',old=read('193-'+branch+'.json');
 const patch=new Map();
 for(const [ix,p] of replacements[branch]){
   assert.equal(ix.length,3);assert.equal(ix[0],0);
   assert(!patch.has(ix.join()));patch.set(ix.join(),p);
 }
 assert.equal(patch.size,left?53:44);
 // Amplitude exponents in h,k,s after sorting. The center pair differs only in h.
 const byH=left?[1,1,1,1,0,0,0,0]:[3,2,2,2,1,1,1,0];
 const byK=[2,2,1,1,1,1,0,0],byS=[4,3,3,2,2,1,1,0];
 const mu=V.map(i=>[byH[i],byK[i],byS[i]]);
 const x=[1,1,2],y=left?[0,1,1]:[1,1,1],z=left?[0,0,1]:[1,0,1];
 const product=[add(x,y,z),add(x,y),add(x,z),x,add(y,z),y,z,[0,0,0]];
 if(!left)[product[3],product[4]]=[product[4],product[3]];
 assert.deepEqual(mu,product);
 for(let i=1;i<8;i++)for(let a=0;a<3;a++)assert(mu[i][a]<=mu[i-1][a]);
 const lift=left?[1,2,1]:[0,0,0],delta=add(...mu),center=delta.map(x=>x/2);
 const power=f=>add(...[...f].map(j=>mu[j]));
 const w=F.map(power);
 // Rebuild all seven plane-pair sums directly from the xor planes. Remove duplicates.
 const endpoint=new Map();
 for(const f of planes.filter(t=>t.includes('0'))){
   const u=power(f),v=power(complement(f));assert.deepEqual(add(u,v),delta);
   const high=u.every((x,j)=>x>=v[j])?u:v;
   assert(high.every((x,j)=>x>=center[j]));
   endpoint.set(high.join(),[high,high===u?v:u]);
 }
 const pairs=[...endpoint.values()].sort(([p],[q])=>p.reduce((s,v,j)=>s+v-q[j],0));
 for(let a=1;a<pairs.length;a++)for(let j=0;j<3;j++)assert(pairs[a][0][j]>=pairs[a-1][0][j]);
 assert.deepEqual(pairs.at(-1)[0],power('0123'));
 const nodes=[[]];
 let prev=[];
 for(const p of pairs){nodes.push([...prev,...p],[...p,...p]);prev=p;}
 const n=nodes.length-1;
 assert.equal(n,left?8:10);
 const dim=add(lift,times(power('0123'),2),[1,1,1]);
 assert.deepEqual(dim,left?[10,15,26]:[19,13,25]);
 assert.equal(old.length,dim[0]*dim[1]*dim[2]);
 // Maps encode polynomials as sums of h^p k^q s^r with integral multiplicity.
 const exps=[],codes=new Map();
 function terms(){
   const map=new Map();
   function append(a,c){
     const e=add(lift,a),id=e.join();
     assert(e.every((x,j)=>Number.isInteger(x)&&x>=0&&x<dim[j]));
     if(!codes.has(id)){codes.set(id,exps.length);exps.push(e);}
     const i=codes.get(id);map.set(i,(map.get(i)||0n)+BigInt(c));
   }
   return [map,append];
 }
 const [rhs,put]=terms();
 for(const f of planes)put(times(power(f),2),28);
 put(delta,224);
 const count=range(n);
 const slopes=count.map(j=>w.map(a=>{
   const [poly,t]=terms();
   t(times(a,2),12);
   for(const e of [...nodes[j],...nodes[j+1]])t(add(a,e),8);
   return [...poly];
 }));
 const caps=count.map(j=>{
   const [poly,t]=terms();
   for(const a of nodes[j])for(const b of nodes[j+1])t(add(a,b),4);
   return [...poly];
 });
 const bin=dim.map(n=>Array(n));
 for(let a=0;a<3;a++)for(let k=0;k<dim[a];k++)bin[a][k]=exps.map(v=>choose(v[a],k));
 const stats={dim,intervals:n,systems:0,reused:0,rotated:0,columns:0,budgets:0,rotationSymmetries:0,excess:0};
 const switches=F.map(f=>F.indexOf([...f].map(v=>v==='3'?'4':v==='4'?'3':v).sort().join('')));
 for(let i=0;i<dim[0];i++)for(let j=0;j<dim[1];j++)for(let k=0;k<dim[2];k++){
   const idx=[i,j,k].join(),before=old[stats.systems++];
   const a=bin[0][i].map((v,m)=>v*bin[1][j][m]*bin[2][k][m]);
   const evalPoly=pol=>{let z=0n;for(const [m,c] of pol)z+=a[m]*c;return z;};
   const cost=evalPoly(rhs);
   const price=cert=>sum(cert[1].map(([t,y])=>(scalar.get(t)?.[1]||0n)*pos(y)));
   const debt=price(before)-pos(before[0])*cost;
   assert(debt>=0n);assert.equal(patch.has(idx),debt>0n,idx);
   const changed=patch.has(idx),cert=changed?patch.get(idx):before;
   if(changed){patch.delete(idx);stats.rotated++;assert.equal(i,0);}
   else stats.reused++;
   assert.equal(cert.length,2);
   const den=pos(cert[0]);
   const global=Array(70).fill(0n),local=count.map(()=>Array(70).fill(0n)),spent=count.map(()=>0n);
   const used=new Set();
   for(const pair of cert[1]){
     assert.equal(pair.length,2);const [t,amount]=pair,y=pos(amount);
     assert(!used.has(t));used.add(t);
     if(scalar.has(t))for(const f of scalar.get(t)[0])global[f]+=y;
     else if(t==='Q'){
       assert(changed&&i===0);spent[n-1]+=y;
       for(let f=0;f<70;f++)local[n-1][f]+=Q[f]*y;
     }else{
       const m=/^S([1-9]\d*)\.([0-9]|1[0-5])$/.exec(t);assert(m,t);
       const row=Number(m[1]);assert(row<n);spent[row]+=y;
       for(const f of site[Number(m[2])])local[row][f]+=y;
     }
   }
   assert.equal(used.has('Q'),changed);
   const difference=price(cert)-den*cost;
   if(difference>0n)stats.excess++;
   assert.equal(difference,0n,idx);
   if(stats.systems===1)assert.equal(cost,616n);
   for(const r of count){
     const budget=evalPoly(caps[r]);
     assert(spent[r]<=den*budget,idx);stats.budgets++;
     if(stats.systems===1)assert.equal(budget,r===0?0n:r===1?32n:64n);
     const vals=slopes[r].map(evalPoly);
     for(let f=0;f<70;f++){
       if(changed&&f<switches[f]){assert.equal(vals[f],vals[switches[f]]);stats.rotationSymmetries++;}
       if(stats.systems===1)assert.equal(vals[f],r===0?28n:r===1?60n:76n);
       assert(global[f]+local[r][f]>=den*vals[f],branch+'/'+idx+'/'+r+'/'+F[f]);stats.columns++;
     }
   }
 }
 assert.equal(patch.size,0);
 return stats;
}
const L=run('L'),R=run('R'),total={};
for(const t of Object.keys(L).slice(2))total[t]=L[t]+R[t];
assert.equal(total.systems,10075);assert.equal(total.rotated,97);assert.equal(total.excess,0);
console.log(JSON.stringify({total,L,R,hashes},null,2));
