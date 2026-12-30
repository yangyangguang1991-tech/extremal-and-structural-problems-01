'use strict';
// Independent enumeration of a maximal-period group. No files are read until
// all groups have been generated. All rows use rounded-up integer weights.
const assert=require('node:assert/strict');
const gcd=(a,b)=>b?gcd(b,a%b):a;
const scale=100000,moduli=new Set();
for(let q=3;q<=65;q++)moduli.add(q);
for(let n=4;n<=10;n++)for(let b=0;b<=n;b++)for(let a=n-b;a<=2*(n-b);a++){
 const p=2**a*3**b;
 for(let y of [p-1,p+1])for(let h=1;h*h<=y;h++)if(y%h===0)for(let q of [h,y/h])
   if(q>=66&&(q<4096||a+b===n))moduli.add(q);
}
const stats={periods:moduli.size,gap:0,roots:0,nodes:0,classes:0};
const proper=new Map(),full=new Map(),binary=[],passByQ={};
function data(q,gap=false){
 const inv=new Int32Array(q),W=new Int32Array(q),U=[];
 let phi=0;
 for(let x=1;x<q;x++)if(gcd(q,x)===1){phi++;if(x*2<q)U.push(x)}
 for(let x of U)if(!inv[x]){
   let z=1,b=x;
   for(let h=phi-1;h;h>>=1){if(h&1)z=z*b%q;b=b*b%q}
   assert.equal(x*z%q,1);
   inv[x]=z;inv[q-x]=q-z;inv[z]=x;inv[q-z]=q-x;
 }
 for(let r=1;r*2<=q;r++){
   let num=gap?scale*(q*q+3*r*r):3*scale*q*q;
   let den=gap?r*q*q:r*(3*q*q-5*r*r);
   let w=Math.ceil(num/den);
   assert.ok(Number.isSafeInteger(w*den)&&w*den>=num&&(w-1)*den<num);
   W[q-r]=W[r]=r===1?w:Math.min(w,W[r-1]);
 }
 return {U,inv,W,prime:phi===q-1};
}
// Larger majorant V for the auxiliary exclusion.
for(let q=66;q<576;q++){
 const {U,inv,W}=data(q,true),R=[1];
 function extend(k,total){
   if(total>=scale){
     stats.gap++;
     let impossible=false;
     for(let i=R.length-1;i>0;i--){
       let r=0;for(let y of R)if(y!==R[i])r+=W[y*inv[R[i]]%q];
       if(r<scale){impossible=true;break}
     }
     assert.ok(impossible,'gap '+q+' '+R);
   }
   if(R.length===10)return;
   for(let i=k;i<U.length;i++){
     let high=total;
     for(let j=i;j<U.length&&j-i<10-R.length;j++)high+=W[U[j]];
     if(high<scale)break;
     R.push(U[i]);extend(i+1,total+W[U[i]]);R.pop();
   }
 }
 let start=0;while(start<U.length&&U[start]<5)start++;
 extend(start,0);
}
for(let q of [...moduli].sort((x,y)=>x-y)){
 const {U,inv,W,prime}=data(q),seen=new Set(),roots=new Set();
 const norm=x=>Math.min(x,q-x);
 function record(R){
    const t=R.length;
    // Canonicalize numerically via the unsigned numerators, not inverse classes.
    const B=R.map(x=>norm(inv[x]));
    let best;
    for(let b of B){
      const key=B.map(z=>norm(z*inv[b]%q)).sort((x,y)=>x-y).join('.');
      if(!best||key<best)best=key;
    }
    if(seen.has(best))return;
    seen.add(best);stats.classes++;
    let isOrbit=true;
    const orbit=new Set();let r=1;
    for(let i=0;i<t;i++){if(!B.includes(r)||orbit.has(r))isOrbit=false;orbit.add(r);r=norm(2*r%q)}
    if(isOrbit&&r===1){binary.push([q,t]);return}
    // Subsets are indexed by masks. Residue multiplicity records all
    // zero subsums after flipping exactly the mask's signs.
    const res=new Int32Array(1<<t),N=new Int32Array(q);
    N[0]=1;
    for(let k=0;k<t;k++)for(let j=0;j<(1<<k);j++){
       const s=(res[j]+B[k])%q;res[(1<<k)+j]=s;N[s]++;
    }
    const total=res[res.length-1];
    for(let mask=0;mask<res.length;mask+=2){
      const s=res[mask],whole=(2*s%q===total);
      if(whole?N[s]!==2:(prime||N[s]!==1))continue;
      const A=B.map((a,i)=>mask&(1<<i)?q-a:a);
      const id=A.map(x=>A.map(y=>inv[x]*y%q).sort((x,y)=>x-y).join(',')).sort()[0];
      (whole?full:proper).set(q+':'+id,{q,A:id.split(',').map(Number)});
    }
 }
 // At each node change the ordering of unchosen elements. Use their
 // individual contribution to the currently weakest row as the order.
 const banned=new Uint8Array(q);
 function visit(R){
    stats.nodes++;
    let lo=Infinity,pivot=0;
    for(let i=R.length-1;i>=0;i--){
      const a=R[i];let val=0;
      for(let y of R)if(y!==a)val+=W[y*inv[a]%q];
      if(val<lo){pivot=a;lo=val}
      if(val+(10-R.length)*W[2]<scale)return;
    }
    if(lo>=scale)record(R);
    const left=10-R.length;
    if(!left)return;
    const undo=[];
    for(let j=1;j<U.length;j++){
      const x=norm(pivot*U[j]%q);
      if(banned[x])continue;
      if(lo+left*W[U[j]]<scale)break;
      let high=lo;
      for(let h=0;h<left&&j+h<U.length;h++)high+=W[U[j+h]];
      if(high<scale)break;
      banned[x]=1;undo.push(x);
      R.push(x);visit(R);R.pop();
    }
    for(const x of undo)banned[x]=0;
 }
 function anchor(R){
   const k=R.slice().sort((x,y)=>x-y).join(',');
   if(roots.has(k))return;
   roots.add(k);stats.roots++;
   for(let x of R)banned[x]=1;
   visit(R);
   for(let x of R)banned[x]=0;
 }
 if(q<=65)anchor([1]);
 else{
   const edge=(q>=4096?[2,3]:[2,3,4]).filter(a=>inv[a]);
   const C=[1];
   function trace(){
      const v=C[C.length-1];
      for(let k of edge){
         const w=norm(v*k%q);
         if(w===1){anchor(C);continue}
         if(C.length===10||C.includes(w))continue;
         C.push(w);trace();C.pop();
      }
   }
   trace();
 }
 if(seen.size)passByQ[q]=seen.size;
 if(process.env.PROGRESS&&(q<100||seen.size))console.error(q,stats.nodes,stats.classes);
}
const reference=JSON.parse(require('node:fs').readFileSync(require('node:path').join(__dirname,'167-family.json'),'utf8'));
const ids=arr=>arr.map(({q,A})=>q+':'+A.join(',')).sort();
assert.deepEqual(ids([...proper.values()]),ids(reference.proper));
assert.deepEqual(ids([...full.values()]),ids(reference.full));
assert.deepEqual(binary.sort(),reference.binary.sort());
assert.deepEqual(passByQ,Object.fromEntries(reference.passByQ.map(x=>[x.q,x.classes])));
console.log(JSON.stringify({stats,passByQ,binary,proper:[...proper.values()],full:[...full.values()]},null,2));
