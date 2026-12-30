'use strict';
// Generate integer dual witnesses. The independent verifier does not use this solver.
const assert=require('node:assert/strict');
const list=n=>Array.from({length:n},(_,i)=>i);
const pc=n=>n.toString(2).split('1').length-1;
const prefix=k=>(1<<k)-1;
const subset=(x,y)=>(x&y)===x;
const A=list(256).filter(m=>pc(m)===4);
const plane=m=>list(8).reduce((s,i)=>m>>i&1?s^i:s,0)===0;
const R=[];
function add(key,b,fn){R.push({key,b,r:A.map(m=>+fn(m))})}
for(const mask of list(256)){
  if(pc(mask)===3)add('T'+mask,1,m=>subset(mask,m));
  if(pc(mask)===5)add('F'+mask,1,m=>subset(m,mask));
  if(pc(mask)===6)for(let j=0;j<8;j++)if(mask>>j&1)add('H'+mask+'.'+j,2,m=>subset(m,mask)&&(m>>j&1));
}
function words(n,d,arr=[],lo=1,res=[]){
 if(arr.length===d)res.push(arr);
 else for(let i=lo;i<=n;i++)words(n,d,arr.concat(i),i,res);
 return res;
}
function gcd(a,b){a=a<0n?-a:a;while(b){const t=a%b;a=b;b=t}return a}
let maxPivots=0;
function exact(rows,c){
  const n=c.length,m=rows.length;
  const basic=list(m).map(i=>i+n),nb=list(n);
  const tab=rows.map(r=>r.v.concat(r.b).map(BigInt));
  tab.push(c.map(x=>-BigInt(x)).concat(0n));
  let D=1n;
  for(let step=0;step<3000;step++){
    let v=-1,w=-1;
    for(let j=0;j<n;j++)if(tab[m][j]<0n&&(v<0||nb[j]<nb[v]))v=j;
    if(v<0){
      maxPivots=Math.max(maxPivots,step);
      const dual=[];
      for(let j=0;j<n;j++)if(nb[j]>=n&&tab[m][j]>0n)dual.push([rows[nb[j]-n].key,tab[m][j]]);
      const div=dual.reduce((d,r)=>gcd(d,r[1]),D);
      return {num:tab[m][n],den:D,cert:[String(D/div),dual.map(([s,x])=>[s,String(x/div)])]};
    }
    for(let i=0;i<m;i++)if(tab[i][v]>0n){
      if(w<0){w=i;continue;}
      const comp=tab[i][n]*tab[w][v]-tab[w][n]*tab[i][v];
      if(comp<0n||comp===0n&&basic[i]<basic[w])w=i;
    }
    assert(w>=0);
    const a=tab[w][v];
    for(let i=0;i<=m;i++)if(i!==w){
      const x=tab[i][v];
      for(let j=0;j<=n;j++)if(j!==v){
        const val=a*tab[i][j]-x*tab[w][j];
        assert.equal(val%D,0n);
        tab[i][j]=val/D;
      }
      tab[i][v]=-x;
    }
    tab[w][v]=D;D=a;
    [basic[w],nb[v]]=[nb[v],basic[w]];
  }
  throw Error('iteration limit');
}
function dual(J,weights){
 const orbits=new Map();
 A.forEach((m,i)=>{
   const key=J.map(k=>pc(prefix(k)&m)).join(',');
   if(!orbits.has(key))orbits.set(key,[]);
   orbits.get(key).push(i);
 });
 const groups=[...orbits.values()];
 const aggregate=row=>groups.map(g=>g.reduce((s,i)=>s+row[i],0));
 const map=new Map();
 for(const r of R){
    const v=aggregate(r.r),sig=v.join('.')+'_'+r.b;
    if(!map.has(sig))map.set(sig,{v,key:r.key,b:r.b});
 }
 const rows=[...map.values()];
 const result=exact(rows,aggregate(weights));
 const opt=weights.reduce((s,w,i)=>plane(A[i])?s+w:s,0);
 if(BigInt(opt)*result.den!==result.num)throw Error('not tight '+J+' '+result.num+'/'+result.den+' vs '+opt);
 return result.cert;
}
// Coefficients of the resource polynomial, doubled to keep them integral.
const mix={};
function addTerms(lists){
 function go(k,fac,j){
    if(j===lists.length){
      const word=[...k].sort().join('');
      mix[word]=(mix[word]||0)+fac;
    } else for(const [i,u] of Object.entries(lists[j]))go(k+i,fac*u,j+1);
 }
 go('',1,0);
}
const T={6:1,7:1,8:1};
addTerms([{7:4,8:6},T,T,T]);
addTerms([{1:1,2:2,3:2},{7:1,8:3},T,T]);
const bad=['1277','1367','1377','2377'];
function weight(m,s){
 let v=1,d=1;
 for(let i=0;i<4;i++){
   v*=Math.max(0,pc(m&prefix(+s[i]))-i);
   d*=1+s.slice(0,i).split('').filter(x=>x===s[i]).length;
 }
 assert.equal(v%d,0);return v/d;
}
const output={};
for(const s of bad)for(const g of Object.keys(mix).sort()){
 const J=[...new Set(Array.from(s+g,Number))].sort();
 const weights=A.map(m=>2*weight(m,g)+mix[g]*weight(m,s));
 output[s+'_'+g]=dual(J,weights);
}
const fs=require('node:fs'),path=require('node:path');
const blob=JSON.stringify(output)+'\n';
const target=path.join(__dirname,'187-pairs.json');
if(process.argv.includes('--save'))fs.writeFileSync(target,blob,{flag:'wx'});
else assert.deepStrictEqual(JSON.parse(fs.readFileSync(target,'utf8')),output);
console.log(JSON.stringify({combinations:Object.keys(output).length,maxPivots,bytes:Buffer.byteLength(blob)}));
